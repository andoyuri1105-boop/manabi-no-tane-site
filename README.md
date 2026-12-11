# まなびのたね

幼児〜小学校低学年の家庭向けプリントを探す、静的な日本語Webサイトです。ビルド手順は不要です。

## 起動

このディレクトリで簡易サーバーを起動します。

```sh
python3 -m http.server 8000
```

ブラウザーで `http://localhost:8000/` を開きます。`index.html` を直接開くと、ブラウザーによってはJavaScriptの動作が制限されます。

## 主なファイル

- `index.html`: ページ枠とSEOメタ情報
- `styles.css`: ブランドカラー、共通レイアウト、レスポンシブ表示
- `app.js`: 教材データ、ページ表示、検索・絞り込み・並び替え
- `assets/thumbs/`: 教材プレビューSVG
- `assets/pdfs/`: 印刷用PDF（実在する無料教材のみ）
- `assets/previews/`: PDF各ページから生成したプレビューPNG

教材を追加するときは `app.js` の `materials` 配列に1件追加し、PDFとプレビュー画像の実ファイルを `assets/` に置きます。数字の数え方教材は `python3 scripts/build-count-worksheets.py` でPDFと各ページのPNGを生成します。「はじめの音でことばさがし」は `python3 scripts/build-first-sound-worksheet.py` でPDFと全ページのPNGを生成します。数字のまとまり教材は `python3 scripts/build-number-bundles.py`、数字の並び順教材は `python3 scripts/build-number-order-worksheet.py` でPDFを生成します。「ひらがな・カタカナさがし」は `python3 scripts/build-kana-search.py` でPDFと全ページPNGを生成します。「ことばをつくろう」は `python3 scripts/build-word-making.py` でPDFを生成します。PDF各ページのPNGは、生成したPDFをPopplerで画像化します。図版の出典とライセンスは `assets/ILLUSTRATION-SOURCES.md` に記録します。PDFを公開しない有料教材は `pdf: null` のままにします。`BRAND` オブジェクトでサイト名、キャッチコピー、ブランドカラーをまとめています。

## 現在の状態

- 21件の教材を掲載。無料19件にはA4 PDF、全21件に個別SVGプレビューを用意し、ダウンロード可能な19件にはPDFの各ページ画像も掲載。数字カテゴリには「1から10まで かぞえよう」「すうじを かぞえよう」「10のまとまり」「数字のめいろ」「すうじの道をすすもう」「数字のじゅんばん」「どちらがおおい？」があります。数える・10をまとまりとして考える・数の大小を比べる・並べ替えや前後の数を考える練習に分かれます。「数字のめいろ」と「すうじの道をすすもう」は、数字を順番にたどる迷路型の練習です。ひらがな・カタカナ、「すうじを かぞえよう」、「10のまとまり」、「ひらがな・カタカナさがし」、「ことばをつくろう」は各10ページの教材です。
- 料金決済、有料PDF配信、広告、アフィリエイト、メール送信、アクセス解析は未接続です。準備中の表示や広告枠だけを表示します。
- 運営者名、所在地、お問い合わせ先は未入力の設定欄です。公開前に実際の情報へ差し替えてください。
- ルーティングは静的ホスティングでも動かせるハッシュURL方式です。
