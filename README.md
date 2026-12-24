# 酔いMAP（YoiMAP）

## 1. アプリ概要

「酔いMAP」は、日本全国の居酒屋やバーを地図上から検索できるWebアプリケーションです。

地域や提供するお酒の種類から店舗を検索し、店舗情報を確認できます。
また、お気に入り登録や検索履歴を利用することで、気になる店舗を簡単に見返すことができます。

## 2. 開発目的

- 居酒屋やバーを地図から簡単に探せるようにする。
- 自分の好みに合ったお酒を提供する店舗を探せるようにする。
- お気に入りの店舗を管理できるようにする。
- 店舗の密集度を視覚的に確認できるようにする。⭐️
- グループ開発を通して、GitHubを利用した共同開発を学ぶ。

## 3. 主な機能

| 機能 | 内容 |
|---|---|
| 地図表示 | 日本全国の地図を表示する |
| 店舗表示 | 地図上に居酒屋やバーのアイコンを表示する |
| 店舗検索 | 地域やお酒の種類から店舗を検索する |
| 店舗詳細 | 店舗名、住所、営業時間、提供するお酒を確認する |
| 新規登録 | 新しい店舗情報を登録する |
| 店舗編集 | 登録した店舗情報を編集する |
| お気に入り | 店舗のお気に入り登録・解除を行う |
| 検索履歴 | 過去の検索履歴を確認する |
| Googleマップ連携 | 店舗をGoogleマップで開く |
| ヒートマップ | 店舗の密集度に応じて地図を色分けする ⭐️ |

※ ⭐️は努力目標です。

## 4. 画面構成

### 4.1 ホーム画面

アプリを起動した際に表示する画面です。

#### 機能

- 日本地図の表示
- 居酒屋やバーのアイコン表示
- 店舗アイコンの選択
- 検索画面への移動
- 新規登録画面への移動
- お気に入り一覧への移動
- 検索履歴への移動
- ヒートマップの表示切り替え ⭐️

### 4.2 検索画面

条件を指定して店舗を検索する画面です。

#### 機能

- 地域名による検索
- 店舗の種類による絞り込み
- 提供するお酒の種類による絞り込み
- 検索条件のリセット
- 検索結果の地図表示

#### 店舗の種類

- すべて
- 居酒屋
- バー

#### お酒の種類

- すべて
- ビール
- 日本酒
- 焼酎
- ワイン
- ウイスキー
- カクテル
- その他

お酒の種類はラジオボタンで選択します。

### 4.3 店舗詳細画面

選択した店舗の情報を確認する画面です。

#### 表示する情報

- 店舗名
- 店舗の種類
- 住所
- 営業時間
- 提供するお酒
- 店舗写真（取得できる場合）

#### 機能

- お気に入り登録
- お気に入り解除
- 店舗編集画面への移動
- Googleマップで店舗を開く
- 前の画面に戻る

### 4.4 新規登録画面

新しい店舗情報を登録する画面です。

#### 入力項目

- 店舗名
- 店舗の種類
- 住所
- 営業時間
- 提供するお酒

#### 機能

- 店舗情報の入力
- お酒の種類の選択
- 入力内容の確認
- 店舗情報の保存
- 保存後に店舗詳細画面へ移動

### 4.5 店舗編集画面

登録済みの店舗情報を編集する画面です。

#### 編集項目

- 店舗名
- 店舗の種類
- 住所
- 営業時間
- 提供するお酒

#### 機能

- 現在の店舗情報の表示
- 店舗情報の変更
- 変更内容の保存
- キャンセル
- 保存後に店舗詳細画面へ移動

※ 編集対象はアプリに登録した独自の店舗情報を基本とします。
Googleから取得した店舗情報の編集方法は別途検討します。

### 4.6 お気に入り一覧画面

お気に入りに登録した店舗を一覧で確認する画面です。

#### 機能

- お気に入り店舗の一覧表示
- 店舗詳細画面への移動
- お気に入り登録の解除

### 4.7 検索履歴画面

過去の検索履歴を確認する画面です。

#### 機能

- 検索履歴の一覧表示
- 過去の検索条件の確認
- 同じ条件での再検索

※ 店舗詳細へ直接移動できるようにするかは検討中です。

## 5. 画面遷移

### 画面遷移図

```mermaid
flowchart TD
    A["ホーム画面"]
    A --> B["検索画面"]
    A --> C["新規登録画面"]
    A --> D["お気に入り一覧"]
    A --> E["検索履歴"]
    A --> F["店舗詳細"]

    B --> A
    C --> F
    D --> F
    E --> B
    F --> G["店舗編集画面"]
    G --> F
    F --> H["Googleマップ"]
```

### 画面遷移の説明

1. ホーム画面で地図を表示する。
2. 検索画面で地域やお酒の種類を選択する。
3. 検索結果をホーム画面の地図に表示する。
4. 店舗アイコンを選択すると店舗詳細画面を表示する。
5. 新規登録した店舗の詳細を確認する。
6. 登録した店舗の情報を編集する。
7. お気に入り一覧から店舗詳細を確認する。
8. 検索履歴から以前の条件で再検索する。
9. 店舗詳細からGoogleマップを開く。

### アプリ完成イメージ

![酔いMAP完成イメージ](酔いMAP絵コンテ.webp)

## 6. ヒートマップ機能 ⭐️

居酒屋やバーの密集度に応じて、地図上に半透明の色を表示します。

| 密集度 | 表示色 |
|---|---|
| 非常に高い | 🔴 赤 |
| 高い | 🟠 オレンジ |
| 普通 | 🟡 黄 |
| 低い | 🟢 緑 |
| 非常に低い | 🔵 青 |
| データ未取得 | 色なし |

### 密集度の計算方法

一定範囲内の店舗数を面積で割って密集度を計算します。

密集度 ＝ 店舗数 ÷ 面積

### 実装予定

- 表示範囲の取得
- 地域ごとの店舗数の取得
- 密集度の計算
- 密集度に応じた色の設定
- ヒートマップの表示切り替え

## 7. 使用技術

| 技術 | 用途 |
|---|---|
| Python | バックエンドの処理 |
| Flask | Webアプリケーションの構築 |
| HTML | 画面構成 |
| CSS | 画面デザイン |
| JavaScript | 地図操作・画面操作 |
| Google Maps JavaScript API | 地図表示 |
| Google Places API | 店舗検索・店舗情報取得 |
| Places Aggregate API | 店舗密集度の取得 ⭐️ |
| SQLite | 独自店舗情報・お気に入り・検索履歴の保存 |
| Git | バージョン管理 |
| GitHub | ソースコードの共有・共同開発 |

※ 使用技術は開発状況に応じて変更する場合があります。

## 8. 開発メンバー

### グループ15

| GitHub ID | 担当 |
|---|---|
| k25006kk | 店舗詳細・新規登録・編集 |
| TUBOMA | リーダー・地図・ヒートマップ |
| NyuNyN | お気に入り・検索履歴・DB |
| momomo-07 | 検索機能・Places API |

### 担当ファイル・具体的な作業内容

各メンバーの担当ファイル、具体的な作業内容、使用する関数名、開発ブランチおよび進捗状況については、以下のリポジトリで管理しています。

- [G15-Discussion（作業内容・進捗管理）](https://github.com/AIT-OOP2-2026/G15-Discussion#作業内容)

開発を開始する前に、自分の担当ファイルと作業内容を確認してください。
また、作業が完了した際は、G15-Discussionのチェックリストを更新してください。

## 9. ディレクトリ構成

以下は予定しているディレクトリ構成です。

```text
Final-G15/
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── 酔いMAP絵コンテ.webp
│
├── templates/
│   ├── index.html
│   ├── search.html
│   ├── detail.html
│   ├── register.html
│   ├── edit.html
│   ├── favorites.html
│   └── history.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── map.js
│
└── instance/
    └── app.db
```

## 10. セットアップ方法

※ 以下は実装時に使用する予定の手順です。

### 10.1 リポジトリの取得

```bash
git clone <リポジトリのURL>
cd Final-G15
```

### 10.2 仮想環境の作成

#### Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 10.3 ライブラリのインストール

```bash
pip install -r requirements.txt
```

### 10.4 APIキーの設定

プロジェクト直下に `.env` ファイルを作成します。

```env
GOOGLE_MAPS_BROWSER_KEY=
GOOGLE_PLACES_SERVER_KEY=
```

各項目にGoogle Maps PlatformのAPIキーを設定します。

使用予定のAPI

- Maps JavaScript API
- Places API (New)
- Places Aggregate API（努力目標）

### 10.5 アプリの起動

```bash
python app.py
```

ブラウザで以下のURLを開きます。

http://127.0.0.1:5000

## 11. APIキーの管理

APIキーはGitHubに公開しません。

`.env` にAPIキーを保存し、`.gitignore` でGitの管理対象から除外します。

### .gitignore

```gitignore
.env
.env.*
!.env.example

.venv/
__pycache__/
*.pyc

instance/
.DS_Store
```

### .env.example

```env
GOOGLE_MAPS_BROWSER_KEY=
GOOGLE_PLACES_SERVER_KEY=
```

### API利用時の注意

- ブラウザ用APIキーには利用可能なウェブサイトとAPIの制限を設定する。
- サーバー用APIキーはバックエンドで管理する。
- APIの使用量と料金を確認する。
- Google Cloudで予算通知を設定する。
- 開発時は可能な限りサンプルデータを使用する。
- APIキーをコミットしない。

## 12. データ管理

SQLiteを使用して、アプリ独自のデータを管理する予定です。

### 店舗情報

- 店舗ID
- 店舗名
- 店舗の種類
- 住所
- 緯度
- 経度
- 営業時間
- 提供するお酒

### お気に入り情報

- お気に入りID
- 店舗ID
- 登録日時

### 検索履歴

- 履歴ID
- 検索地域
- 店舗の種類
- お酒の種類
- 検索日時

Googleから取得する店舗情報は、Google Maps Platformの利用条件に従って取り扱います。

## 13. 開発ルール

- 各自の担当機能をブランチで開発する。
- Pull Requestを使用してmainブランチに統合する。
- Pull Requestに実装内容を記載する。
- 作業の進捗をグループ内で共有する。
- 仕様変更が発生した場合は全員に共有する。
- 他のメンバーのコードを確認する。
- APIキーをGitHubに公開しない。
- 作業報告書にPull RequestのURLを記載する。
- 各自の担当ファイルと具体的な作業内容は[G15-Discussion](https://github.com/AIT-OOP2-2026/G15-Discussion)で確認する。
- 作業が完了した際は、G15-Discussionのチェックリストを更新する。

### ブランチ名

| 担当 | ブランチ名 |
|---|---|
| 地図 | feature/map |
| 検索 | feature/search |
| 店舗詳細・登録・編集 | feature/shop |
| お気に入り・検索履歴 | feature/favorites-history |

### 共通変数名

各機能で同じデータを扱うため、以下の変数名を共通で使用します。

| 内容 | 変数名 |
|---|---|
| 店舗ID | `shop_id` |
| Google店舗ID | `google_place_id` |
| 店舗名 | `shop_name` |
| 店舗の種類 | `shop_type` |
| 住所 | `address` |
| 緯度 | `latitude` |
| 経度 | `longitude` |
| 営業時間 | `opening_hours` |
| お酒の種類 | `alcohol_types` |
| お気に入り状態 | `is_favorite` |
| 検索条件 | `search_conditions` |
| 検索結果 | `search_results` |
| 検索履歴 | `search_history` |

### 共通関数

各担当で使用する関数名を以下のように統一します。

| 機能 | 関数名 |
|---|---|
| 地図の初期化 | `init_map()` |
| 店舗アイコン表示 | `show_markers(shops)` |
| 店舗検索 | `search_shops()` |
| 店舗詳細取得 | `get_shop_detail(shop_id)` |
| 店舗新規登録 | `register_shop(shop_data)` |
| 店舗編集 | `update_shop(shop_id, shop_data)` |
| お気に入り登録 | `add_favorite(shop_id)` |
| お気に入り解除 | `remove_favorite(shop_id)` |
| お気に入り一覧取得 | `get_favorites()` |
| 検索履歴保存 | `save_search_history(search_conditions)` |
| 検索履歴取得 | `get_search_history()` |
| 店舗密集度取得 | `get_shop_density()` |

### 店舗データの共通形式

店舗情報を受け渡す際は、以下の形式を基本とします。

```json
{
    "shop_id": 1,
    "google_place_id": null,
    "shop_name": "サンプル居酒屋",
    "shop_type": "izakaya",
    "address": "愛知県名古屋市",
    "latitude": 35.1709,
    "longitude": 136.8815,
    "opening_hours": "17:00〜23:00",
    "alcohol_types": ["beer", "sake"],
    "is_favorite": false,
    "source": "local"
}
```

### 店舗の種類

| 表示名 | 使用する値 |
|---|---|
| 居酒屋 | `izakaya` |
| バー | `bar` |

### お酒の種類

| 表示名 | 使用する値 |
|---|---|
| ビール | `beer` |
| 日本酒 | `sake` |
| 焼酎 | `shochu` |
| ワイン | `wine` |
| ウイスキー | `whisky` |
| カクテル | `cocktail` |
| その他 | `other` |

### 共通データの変更

- 共通の変数名や関数名を変更するときは、全員に共有する。
- 店舗データの項目を追加するときは、他の担当への影響を確認する。
- 関数の引数や戻り値を変更するときは、呼び出し元の担当者に共有する。
- JavaScriptとPython間で送受信するJSONのキーは共通変数名に統一する。
- Googleから取得した情報と独自登録した情報を区別する。

## 14. 開発スケジュール

| 授業 | 作業内容 |
|---|---|
| 第12回 | 企画・仕様決定・画面設計・役割分担 |
| 第13回 | 各機能の実装・API連携・DB連携 |
| 第14回 | 機能統合・バグ修正・発表準備 |
| 第15回 | 成果発表・相互評価 |

## 15. 今後の追加機能

- ヒートマップ表示
- 現在営業中の店舗検索
- 予算による店舗検索
- 現在地からの店舗検索
- 店舗情報の比較
- 店舗情報の削除

## 16. デモ動画

完成後にデモ動画のリンクを追加します。

## 17. 参考資料

- [Google Maps Platform](https://developers.google.com/maps)
- [Google Maps JavaScript API](https://developers.google.com/maps/documentation/javascript)
- [Google Places API](https://developers.google.com/maps/documentation/places/web-service)
- [Places Aggregate API](https://developers.google.com/maps/documentation/places-aggregate)
- [Flask公式ドキュメント](https://flask.palletsprojects.com/)
- [SQLite公式サイト](https://www.sqlite.org/)