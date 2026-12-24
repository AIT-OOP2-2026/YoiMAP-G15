"""お気に入りの登録・解除・取得を行うルート。

app.py で app.register_blueprint(favorite_bp) として登録する。
SQLの処理は database/db.py に任せ、ここではリクエストとレスポンスだけを扱う。

| メソッド | URL                      | 内容                       |
|----------|--------------------------|----------------------------|
| GET      | /favorites               | お気に入り一覧画面         |
| GET      | /api/favorites           | お気に入り一覧の取得(JSON) |
| POST     | /api/favorites/<shop_id> | お気に入り登録             |
| DELETE   | /api/favorites/<shop_id> | お気に入り解除             |
"""

from flask import Blueprint, jsonify, render_template

from database.db import (
    ALCOHOL_TYPES,
    SHOP_TYPES,
    add_favorite,
    get_favorites,
    remove_favorite,
)

favorite_bp = Blueprint("favorite", __name__)


@favorite_bp.get("/favorites")
def favorites_page():
    """お気に入り一覧画面を表示する。テンプレートでは favorites を使用する。"""
    return render_template(
        "favorites.html",
        favorites=get_favorites(),
        # "beer" → "ビール" のように表示名へ変換するための対応表
        shop_type_labels=SHOP_TYPES,
        alcohol_type_labels=ALCOHOL_TYPES,
    )


@favorite_bp.get("/api/favorites")
def favorites_list():
    """お気に入り一覧をJSONで返す。"""
    return jsonify({"favorites": get_favorites()})


@favorite_bp.post("/api/favorites/<int:shop_id>")
def favorite_add(shop_id):
    """お気に入りに登録する。登録済みの場合も成功として扱う。"""
    if not add_favorite(shop_id):
        return jsonify({"error": "店舗が見つかりません。"}), 404
    return jsonify({"shop_id": shop_id, "is_favorite": True})


@favorite_bp.delete("/api/favorites/<int:shop_id>")
def favorite_remove(shop_id):
    """お気に入りを解除する。

    未登録の場合も「お気に入りではない」という結果は同じなので、成功として扱う。
    """
    remove_favorite(shop_id)
    return jsonify({"shop_id": shop_id, "is_favorite": False})
