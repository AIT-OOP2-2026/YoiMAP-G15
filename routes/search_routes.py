# 検索画面ルーティング・検索API
from flask import Blueprint, jsonify, render_template, request

from services.google_places import search_shops

search_bp = Blueprint("search", __name__)


@search_bp.route("/search", methods=["GET"])
def search_page():
    return render_template("search.html")


@search_bp.route("/api/shops/search", methods=["GET", "POST"])
def api_search_shops():
    if request.method == "POST":
        body = request.get_json(silent=True) or {}
        search_conditions = body.get("search_conditions", body)
    else:
        search_conditions = {
            "area": request.args.get("area", ""),
            "shop_type": request.args.get("shop_type", "all"),
            "alcohol_type": request.args.get("alcohol_type", "all"),
        }

    result = search_shops(search_conditions)
    return jsonify(result), 200