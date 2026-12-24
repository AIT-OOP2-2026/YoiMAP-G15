#  地域名・住所 -> (latitude, longitude) ジオコーディング
import json
import os
from typing import Any
from urllib import error, parse, request

GEOCODE_URL = "https://maps.googleapis.com/maps/api/geocode/json"

AREA_FALLBACK_COORDS: dict[str, tuple[float, float]] = {
    "名古屋": (35.1709, 136.8815),
    "栄": (35.1697, 136.9082),
    "豊田": (35.0824, 137.1561),
    "東京": (35.6812, 139.7671),
    "新宿": (35.6896, 139.7006),
    "大阪": (34.7024, 135.4959),
}


def geocode_area(area: str) -> dict[str, Any] | None:
    """地域名から緯度・経度と整形済み住所を取得する。未取得時はNoneを返す。"""
    query = (area or "").strip()
    if not query:
        return None

    api_key = os.getenv("GOOGLE_PLACES_SERVER_KEY", "").strip() or os.getenv("GOOGLE_MAPS_SERVER_KEY", "").strip()
    if api_key:
        params = parse.urlencode({"address": query, "language": "ja", "region": "jp", "key": api_key})
        url = f"{GEOCODE_URL}?{params}"
        try:
            with request.urlopen(url, timeout=8) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if data.get("status") == "OK" and data.get("results"):
                top = data["results"][0]
                loc = (top.get("geometry") or {}).get("location") or {}
                if loc.get("lat") is not None and loc.get("lng") is not None:
                    return {
                        "latitude": float(loc["lat"]),
                        "longitude": float(loc["lng"]),
                        "formatted_address": top.get("formatted_address") or query,
                    }
        except (error.URLError, error.HTTPError, TimeoutError, json.JSONDecodeError, ValueError):
            pass

    for key, (lat, lng) in AREA_FALLBACK_COORDS.items():
        if key in query:
            return {"latitude": lat, "longitude": lng, "formatted_address": query}
    return None