"""検索履歴の保存・取得を行うルート。

app.py で app.register_blueprint(history_bp) として登録する。
SQLの処理は database/db.py に任せ、ここではリクエストとレスポンスだけを扱う。

| メソッド | URL          | 内容                     |
|----------|--------------|--------------------------|
| GET      | /history     | 検索履歴画面             |
| GET      | /api/history | 検索履歴の取得(JSON)     |
| POST     | /api/history | 検索履歴の保存(JSON)     |

検索機能のPython側から保存する場合は、このAPIを経由せず
database.db.save_search_history() を直接呼び出せばよい。
（両方で保存すると履歴が二重になるので、どちらか一方だけを使うこと）
"""

from flask import Blueprint, jsonify, render_template, request

from database.db import (
    ALCOHOL_TYPES,
    SHOP_TYPES,
    get_search_history,
    save_search_history,
)

history_bp = Blueprint("history", __name__)


@history_bp.get("/history")
def history_page():
    """検索履歴画面を表示する。テンプレートでは search_history を使用する。"""
    return render_template(
        "history.html",
        search_history=get_search_history(),
        # "beer" → "ビール" のように表示名へ変換するための対応表
        shop_type_labels=SHOP_TYPES,
        alcohol_type_labels=ALCOHOL_TYPES,
    )


@history_bp.get("/api/history")
def history_list():
    """検索履歴をJSONで返す。"""
    return jsonify({"search_history": get_search_history()})


@history_bp.post("/api/history")
def history_save():
    """JSONで受け取った検索条件を履歴に保存する。

    リクエスト例:
        {"area": "名古屋市", "shop_type": "izakaya", "alcohol_types": "beer"}
    """
    # silent=True: JSONとして読めない場合は例外ではなく None が返る
    search_conditions = request.get_json(silent=True)
    if not isinstance(search_conditions, dict):
        return jsonify({"error": "検索条件をJSON形式で送信してください。"}), 400

    try:
        history_id = save_search_history(search_conditions)
    except ValueError as error:
        # 決められた値以外が指定された場合
        return jsonify({"error": str(error)}), 400
    return jsonify({"history_id": history_id}), 201
