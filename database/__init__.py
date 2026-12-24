"""データベースの初期化。

app.py から次のように呼び出す:

    from database import init_app
    init_app(app)

依存の向き: app.py → database/__init__.py → database/db.py
（循環importを防ぐため、db.py からこのファイルをimportしない）
"""

from contextlib import closing
from pathlib import Path

from database.db import get_db_connection

SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def init_app(app):
    """保存先を設定し、テーブルを用意する。アプリ起動時に1回呼び出す。"""
    # 標準の保存先は instance/app.db。
    # テストなどで app.config["DATABASE"] が設定済みなら、そちらを優先する。
    app.config.setdefault("DATABASE", str(Path(app.instance_path) / "app.db"))

    # SQLiteはフォルダーを自動作成しないため、先に作っておく
    Path(app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)

    with app.app_context():
        init_db()


def init_db():
    """schema.sql を実行してテーブルを作成する（既存のデータは消えない）。"""
    with closing(get_db_connection()) as conn:
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
