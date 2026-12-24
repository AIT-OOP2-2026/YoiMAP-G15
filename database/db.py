"""SQLiteへの接続と、お気に入り・検索履歴のデータ操作。

他の担当機能からは次のように利用する:

    from database.db import get_db_connection, is_favorite, save_search_history

どの関数もFlaskのリクエスト処理中（アプリケーションコンテキスト内）で呼び出すこと。
"""

import json
import sqlite3
from contextlib import closing

from flask import current_app

# README「店舗の種類」「お酒の種類」で決めた共通の値（使用する値: 画面での表示名）
SHOP_TYPES = {"izakaya": "居酒屋", "bar": "バー"}
ALCOHOL_TYPES = {
    "beer": "ビール",
    "sake": "日本酒",
    "shochu": "焼酎",
    "wine": "ワイン",
    "whisky": "ウイスキー",
    "cocktail": "カクテル",
    "other": "その他",
}


# ---------- 接続・共通処理 ----------

def get_db_connection():
    """SQLiteへの接続を新しく作って返す。使い終わったら呼び出し側で閉じること。

    使用例（closing が接続を閉じ、with conn が commit / rollback を行う）:

        with closing(get_db_connection()) as conn, conn:
            conn.execute("INSERT INTO ...", (...))
    """
    conn = sqlite3.connect(current_app.config["DATABASE"])
    # row["shop_name"] のように列名で値を取り出せるようにする
    conn.row_factory = sqlite3.Row
    # SQLiteの外部キー制約は初期状態で無効なので、接続のたびに有効化する
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def shop_row_to_dict(row, is_favorite):
    """shopsテーブルの1行を、README「店舗データの共通形式」の辞書に変換する。"""
    return {
        "shop_id": row["shop_id"],
        "google_place_id": row["google_place_id"],
        "shop_name": row["shop_name"],
        "shop_type": row["shop_type"],
        "address": row["address"],
        "latitude": row["latitude"],
        "longitude": row["longitude"],
        "opening_hours": row["opening_hours"],
        # DBにはJSON文字列で保存しているため、リストに戻す
        "alcohol_types": json.loads(row["alcohol_types"]),
        "is_favorite": is_favorite,
        "source": row["source"],
    }


# ---------- お気に入り ----------

def add_favorite(shop_id):
    """お気に入りに登録する。

    登録できた場合と、すでに登録済みの場合は True、
    shopsテーブルに店舗が存在しない場合は False を返す。
    """
    try:
        with closing(get_db_connection()) as conn, conn:
            conn.execute(
                "INSERT INTO favorites (shop_id) VALUES (?) "
                "ON CONFLICT (shop_id) DO NOTHING",
                (shop_id,),
            )
    except sqlite3.IntegrityError:
        # 外部キー制約違反 = 存在しない店舗ID
        return False
    return True


def remove_favorite(shop_id):
    """お気に入りを解除する。解除したら True、未登録だったら False を返す。"""
    with closing(get_db_connection()) as conn, conn:
        cursor = conn.execute("DELETE FROM favorites WHERE shop_id = ?", (shop_id,))
        return cursor.rowcount > 0


def get_favorites():
    """お気に入り店舗を、新しく登録した順のリストで返す。

    各要素は店舗データの共通形式に、登録日時 created_at を加えた辞書。
    google_place_id だけを保存した店舗は、shop_name などが None になる。
    """
    with closing(get_db_connection()) as conn:
        rows = conn.execute(
            """
            SELECT shops.*, favorites.created_at
            FROM favorites
            JOIN shops ON shops.shop_id = favorites.shop_id
            ORDER BY favorites.favorite_id DESC
            """
        ).fetchall()
    return [
        {**shop_row_to_dict(row, is_favorite=True), "created_at": row["created_at"]}
        for row in rows
    ]


def is_favorite(shop_id):
    """店舗がお気に入り登録済みなら True を返す（店舗詳細画面などで使用）。"""
    with closing(get_db_connection()) as conn:
        row = conn.execute(
            "SELECT 1 FROM favorites WHERE shop_id = ?", (shop_id,)
        ).fetchone()
    return row is not None


# ---------- 検索履歴 ----------

def _normalize_condition(search_conditions, key, allowed_values=None):
    """検索条件を1項目取り出して検証する。「指定なし・すべて」は None に統一する。"""
    value = search_conditions.get(key)
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError(f"{key} は文字列で指定してください。")

    value = value.strip()
    if value in ("", "all"):
        return None
    if allowed_values is not None and value not in allowed_values:
        raise ValueError(f"{key} の値が正しくありません。")
    return value


def save_search_history(search_conditions):
    """検索条件を履歴に保存し、履歴ID（history_id）を返す。

    search_conditions の例:
        {"area": "名古屋市", "shop_type": "izakaya", "alcohol_types": "beer"}

    省略・None・空文字・"all" は「指定なし・すべて」として扱う。
    決められた値以外が渡された場合は ValueError を発生させる。
    """
    values = (
        _normalize_condition(search_conditions, "area"),
        _normalize_condition(search_conditions, "shop_type", SHOP_TYPES),
        _normalize_condition(search_conditions, "alcohol_types", ALCOHOL_TYPES),
    )
    with closing(get_db_connection()) as conn, conn:
        cursor = conn.execute(
            "INSERT INTO search_history (area, shop_type, alcohol_types) "
            "VALUES (?, ?, ?)",
            values,
        )
        return cursor.lastrowid


def get_search_history():
    """検索履歴を、新しい順の辞書のリストで返す。

    area / shop_type / alcohol_types は、そのまま再検索の条件として使える。
    """
    with closing(get_db_connection()) as conn:
        rows = conn.execute(
            """
            SELECT history_id, area, shop_type, alcohol_types, searched_at
            FROM search_history
            ORDER BY history_id DESC
            """
        ).fetchall()
    return [dict(row) for row in rows]
