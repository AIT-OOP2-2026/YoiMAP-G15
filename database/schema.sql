-- 酔いMAP テーブル定義（README「12. データ管理」に対応）
-- アプリ起動時に毎回実行されるため、IF NOT EXISTS で既存データを残す。
-- 注意: 作成済みのテーブルには列の変更が反映されない。
--       開発中に定義を変えたときは instance/app.db を削除して作り直すこと。

-- 店舗情報
CREATE TABLE IF NOT EXISTS shops (
    shop_id         INTEGER PRIMARY KEY AUTOINCREMENT,  -- 店舗ID
    google_place_id TEXT UNIQUE,                        -- Google店舗ID（独自登録の店舗は NULL）
    shop_name       TEXT,                               -- 店舗名
    shop_type       TEXT CHECK (shop_type IN ('izakaya', 'bar')),  -- 店舗の種類
    address         TEXT,                               -- 住所
    latitude        REAL,                               -- 緯度
    longitude       REAL,                               -- 経度
    opening_hours   TEXT,                               -- 営業時間
    alcohol_types   TEXT NOT NULL DEFAULT '[]',         -- お酒の種類（JSON配列の文字列 例: ["beer", "sake"]）
    source          TEXT NOT NULL DEFAULT 'local'
                    CHECK (source IN ('local', 'google')),  -- 独自登録 / Google取得の区別

    -- 独自登録の店舗は店舗名と種類が必須。
    -- Googleの店舗は利用条件上、店舗名などを保存せず google_place_id だけでも登録できる。
    CHECK (
        (source = 'local' AND shop_name IS NOT NULL AND shop_type IS NOT NULL)
        OR (source = 'google' AND google_place_id IS NOT NULL)
    )
);

-- お気に入り情報
CREATE TABLE IF NOT EXISTS favorites (
    favorite_id INTEGER PRIMARY KEY AUTOINCREMENT,      -- お気に入りID
    shop_id     INTEGER NOT NULL UNIQUE,                -- 店舗ID（UNIQUE で二重登録を防ぐ）
    created_at  TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),  -- 登録日時
    -- 店舗が削除されたら、お気に入りも自動で削除する
    FOREIGN KEY (shop_id) REFERENCES shops (shop_id) ON DELETE CASCADE
);

-- 検索履歴（各条件の NULL は「指定なし・すべて」を表す）
CREATE TABLE IF NOT EXISTS search_history (
    history_id    INTEGER PRIMARY KEY AUTOINCREMENT,    -- 履歴ID
    area          TEXT,                                 -- 検索地域
    shop_type     TEXT,                                 -- 店舗の種類
    alcohol_types TEXT,                                 -- お酒の種類（ラジオボタンで選んだ1つの値）
    searched_at   TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))  -- 検索日時
);
