# 全文マニュアルの作り方（12/24〜）

- `master.html`：原本（組み立て版）。内容の修正はこのファイル、またはこれを作る元の原稿に入れる。
- `brush.py`：原本から、公開用の `manual.html`（通常表示／管理者表示の切り替え付き）を作る。
  - 実行：`python3 src/brush.py .`（リポジトリの一番上で）
- `index.html` はホーム（表紙）。以前の `index.html#4-3` のようなリンクは、自動で `manual.html` に送られる。
- 内容を直したら、`master.html` を更新 → `brush.py` を実行 → `manual.html` をコミットする。`index.html` を全文で上書きしない。

## 試作版（会社のマニュアル形式） trial/
- 中身は src/trial/ch3.py（章ごとのページ）と src/trial/kit.py（デザイン・部品）
- 作り直し: `python3 src/trial/build.py .` で trial/ 以下を書き出す（trial/ は直接編集しない）
