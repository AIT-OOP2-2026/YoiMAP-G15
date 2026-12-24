# Places API (New) 検索・SQLite独自店舗との統合
import json
import os
import sqlite3
from typing import Any
from urllib import error, request

from services.google_maps import geocode_area

PLACES_SEARCH_TEXT_URL = "https://places.googleapis.com/v1/places:searchText"

ALLOWED_SHOP_TYPES = {"all", "izakaya", "bar"}
ALLOWED_ALCOHOL_TYPES = {"all", "beer", "sake", "shochu", "wine", "whisky", "cocktail", "other"}

SHOP_TYPE_LABELS = {"all": "居酒屋 バー", "izakaya": "居酒屋", "bar": "バー"}
ALCOHOL_LABELS = {
    "beer": "ビール",
    "sake": "日本酒",
    "shochu": "焼酎",
    "wine": "ワイン",
    "whisky": "ウイスキー",
    "cocktail": "カクテル",
    "other": "お酒",
}


def normalize_search_conditions(search_conditions: dict[str, Any] | None) -> dict[str, str]:
    cond = search_conditions or {}
    area = str(cond.get("area", "")).strip()
    shop_type = str(cond.get("shop_type", "all")).strip()
    alcohol_type = str(cond.get("alcohol_type", "all")).strip()
    return {
        "area": area,
        "shop_type": shop_type if shop_type in ALLOWED_SHOP_TYPES else "all",
        "alcohol_type": alcohol_type if alcohol_type in ALLOWED_ALCOHOL_TYPES else "all",
    }


def _parse_alcohol_types(raw: Any) -> list[str]:
    valid = ALLOWED_ALCOHOL_TYPES - {"all"}
    if isinstance(raw, list):
        return [str(v) for v in raw if str(v) in valid]
    if isinstance(raw, str) and raw:
        try:
            parsed = json.loads(raw)
            if isinstance(parsed, list):
                return [str(v) for v in parsed if str(v) in valid]
        except json.JSONDecodeError:
            return [v.strip() for v in raw.split(",") if v.strip() in valid]
    return []


def _get_favorite_place_ids(db_path: str) -> set[str]:
    if not os.path.exists(db_path):
        return set()
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(
            """
            SELECT s.google_place_id
            FROM favorites f
            JOIN shops s ON f.shop_id = s.shop_id
            WHERE s.google_place_id IS NOT NULL
            """
        ).fetchall()
        return {r[0] for r in rows if r[0]}
    except sqlite3.Error:
        return set()
    finally:
        conn.close()


def _search_local_shops(db_path: str, cond: dict[str, str], fav_ids: set[str]) -> list[dict[str, Any]]:
    if not os.path.exists(db_path):
        return []
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        sql = (
            "SELECT shop_id, google_place_id, shop_name, shop_type, address, "
            "latitude, longitude, opening_hours, alcohol_types FROM shops WHERE 1=1"
        )
        params: list[Any] = []
        if cond["area"]:
            sql += " AND (address LIKE ? OR shop_name LIKE ?)"
            params.extend([f"%{cond['area']}%", f"%{cond['area']}%"])
        if cond["shop_type"] != "all":
            sql += " AND shop_type = ?"
            params.append(cond["shop_type"])
        rows = conn.execute(sql, params).fetchall()
    except sqlite3.Error:
        return []
    finally:
        conn.close()

    shops: list[dict[str, Any]] = []
    for row in rows:
        alcohols = _parse_alcohol_types(row["alcohol_types"])
        if cond["alcohol_type"] != "all" and cond["alcohol_type"] not in alcohols:
            continue
        pid = row["google_place_id"]
        shops.append(
            {
                "shop_id": row["shop_id"],
                "google_place_id": pid,
                "shop_name": row["shop_name"],
                "shop_type": row["shop_type"],
                "address": row["address"],
                "latitude": row["latitude"],
                "longitude": row["longitude"],
                "opening_hours": row["opening_hours"],
                "alcohol_types": alcohols,
                "is_favorite": bool(pid and pid in fav_ids),
                "source": "local",
            }
        )
    return shops


def _infer_shop_type(types: list[str], name: str, requested: str) -> str:
    if requested in {"izakaya", "bar"}:
        return requested
    lowered = {t.lower() for t in types}
    if "bar" in lowered or "night_club" in lowered or "バー" in name:
        return "bar"
    return "izakaya"


def _fetch_google_places(
    cond: dict[str, str], area_geo: dict[str, Any] | None, fav_ids: set[str]
) -> tuple[list[dict[str, Any]], str | None]:
    api_key = os.getenv("GOOGLE_PLACES_SERVER_KEY", "").strip()
    if not api_key:
        return [], "GOOGLE_PLACES_SERVER_KEY 未設定のため、独自DB/サンプルのみで検索しました。"

    parts = [p for p in [cond["area"], SHOP_TYPE_LABELS[cond["shop_type"]]] if p]
    if cond["alcohol_type"] != "all":
        parts.append(ALCOHOL_LABELS[cond["alcohol_type"]])

    payload: dict[str, Any] = {"textQuery": " ".join(parts), "languageCode": "ja", "maxResultCount": 15}
    if area_geo:
        payload["locationBias"] = {
            "circle": {
                "center": {"latitude": area_geo["latitude"], "longitude": area_geo["longitude"]},
                "radius": 3000.0,
            }
        }

    req = request.Request(
        PLACES_SEARCH_TEXT_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "X-Goog-Api-Key": api_key,
            "X-Goog-FieldMask": (
                "places.id,places.displayName,places.formattedAddress,"
                "places.location,places.types,places.currentOpeningHours.weekdayDescriptions"
            ),
        },
        method="POST",
    )

    try:
        with request.urlopen(req, timeout=8) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except (error.URLError, error.HTTPError, TimeoutError, json.JSONDecodeError) as exc:
        return [], f"Places API 取得エラー: {exc}"

    shops: list[dict[str, Any]] = []
    for place in body.get("places", []):
        loc = place.get("location") or {}
        if loc.get("latitude") is None or loc.get("longitude") is None:
            continue
        pid = place.get("id")
        name = (place.get("displayName") or {}).get("text") or "名称未設定"
        hours_list = (place.get("currentOpeningHours") or {}).get("weekdayDescriptions") or []
        shops.append(
            {
                "shop_id": None,
                "google_place_id": pid,
                "shop_name": name,
                "shop_type": _infer_shop_type(place.get("types") or [], name, cond["shop_type"]),
                "address": place.get("formattedAddress") or "",
                "latitude": loc["latitude"],
                "longitude": loc["longitude"],
                "opening_hours": " / ".join(hours_list[:2]) if hours_list else None,
                "alcohol_types": [cond["alcohol_type"]] if cond["alcohol_type"] != "all" else [],
                "is_favorite": bool(pid and pid in fav_ids),
                "source": "google",
            }
        )
    return shops, None


def _fallback_samples(cond: dict[str, str], area_geo: dict[str, Any] | None) -> list[dict[str, Any]]:
    base_lat = area_geo["latitude"] if area_geo else 35.1709
    base_lng = area_geo["longitude"] if area_geo else 136.8815
    label = cond["area"] or "名古屋"
    samples = [
        {
            "shop_id": 1,
            "google_place_id": None,
            "shop_name": f"{label}ほろよい酒場",
            "shop_type": "izakaya",
            "address": f"{label}駅前1-2-3",
            "latitude": base_lat + 0.0015,
            "longitude": base_lng + 0.0012,
            "opening_hours": "17:00〜23:30",
            "alcohol_types": ["beer", "sake", "shochu"],
            "is_favorite": False,
            "source": "local",
        },
        {
            "shop_id": 2,
            "google_place_id": None,
            "shop_name": f"{label}モルト＆カクテル",
            "shop_type": "bar",
            "address": f"{label}本通2-4-5",
            "latitude": base_lat - 0.0014,
            "longitude": base_lng + 0.0021,
            "opening_hours": "18:00〜02:00",
            "alcohol_types": ["whisky", "cocktail", "wine"],
            "is_favorite": False,
            "source": "local",
        },
    ]
    return [
        s
        for s in samples
        if (cond["shop_type"] == "all" or s["shop_type"] == cond["shop_type"])
        and (cond["alcohol_type"] == "all" or cond["alcohol_type"] in s["alcohol_types"])
    ]


def search_shops(search_conditions: dict[str, Any] | None = None, db_path: str = "instance/app.db") -> dict[str, Any]:
    """共通関数 search_shops() のバックエンド実装。"""
    cond = normalize_search_conditions(search_conditions)
    area_geo = geocode_area(cond["area"]) if cond["area"] else None
    fav_ids = _get_favorite_place_ids(db_path)

    local_shops = _search_local_shops(db_path, cond, fav_ids)
    google_shops, warning = _fetch_google_places(cond, area_geo, fav_ids)

    known_pids = {s["google_place_id"] for s in local_shops if s.get("google_place_id")}
    merged = list(local_shops)
    for g in google_shops:
        if g.get("google_place_id") and g["google_place_id"] in known_pids:
            continue
        merged.append(g)

    if not merged and warning:
        merged = _fallback_samples(cond, area_geo)

    return {
        "search_conditions": cond,
        "center": {"latitude": area_geo["latitude"], "longitude": area_geo["longitude"]} if area_geo else None,
        "search_results": merged,
        "warning": warning,
    }