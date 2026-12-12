# イラスト素材の出典・ライセンス

| 教材 | 素材 | 作者 | ライセンス | 取得先・加工 |
|---|---|---|---|---|
| はじめの音でことばさがし | PDF内の線画（雨、犬、牛、いちご、猫、傘、うさぎ、靴、りんご、星、えんぴつ、かめ、くま、さかな、おにぎり、ふね、たこ、まくら、とけい、ひこうき、花） | まなびのたね（本教材用に独自作成） | 外部素材不使用。オリジナルベクター図形。教材の利用条件はPDF記載のとおり | `scripts/build-first-sound-worksheet.py` 内に作図。PDFとWebプレビューに掲載 |
| はじめの音でことばさがし | 教材サムネイル内の図 | まなびのたね（本教材用に独自作成） | 外部素材不使用。オリジナルSVG | `assets/thumbs/first-sound-word-search.svg` |

| ひらがな・カタカナさがし | 絵カード内の線画（ひらがな・カタカナの語彙） | まなびのたね（本教材用に独自作成） | 外部素材不使用。ReportLabによるオリジナルベクター図形。教材の利用条件はPDF記載のとおり | `scripts/build-kana-search.py` 内に作図。PDFと全ページのWebプレビューに掲載 |
| ひらがな・カタカナさがし | 教材サムネイル内の図 | まなびのたね（本教材用に独自作成） | 外部素材不使用。オリジナルSVG | `assets/thumbs/kana-search.svg` |

| 教材 | 素材 | 作者 | ライセンス・出典 | 取得先・加工 |
|---|---|---|---|---|
| ひらがな・カタカナさがし | 犬・牛・馬・椅子の線画 | まなびのたね（OpenAI ImageGenで生成し、教材用に調整） | 外部素材不使用。第三者素材・外部ライセンス素材は不使用 | `assets/illustrations/{dog,cow,horse,chair}.png`。`scripts/build-kana-search.py` で配置し、PDF・全ページプレビュー・教材サムネイルを更新 |
| 春のはなをぬろう | チューリップ・ちょうの線画 | まなびのたね（OpenAI ImageGenで生成し、教材用に調整） | 外部素材不使用。第三者素材・外部ライセンス素材は不使用 | `assets/illustrations/{spring-flower,butterfly}.png`。`scripts/update-illustrated-worksheets.py` でPDFに配置し、プレビューを再生成。教材サムネイルにも掲載 |
| なつの うみのぬりえ | 魚・かに・貝の線画 | まなびのたね（OpenAI ImageGenで生成し、教材用に調整） | 外部素材不使用。第三者素材・外部ライセンス素材は不使用 | `assets/illustrations/{fish,crab,shell}.png`。`scripts/update-illustrated-worksheets.py` でPDFに配置し、プレビューを再生成。教材サムネイルにも掲載 |
| のりもの おなまえカード | 消防車・バス・ごみ収集車の線画 | まなびのたね（OpenAI ImageGenで生成し、教材用に調整） | 外部素材不使用。第三者素材・外部ライセンス素材は不使用 | `assets/illustrations/{fire-engine,bus,garbage-truck}.png`。`scripts/update-illustrated-worksheets.py` でPDFに配置し、プレビューを再生成。教材サムネイルにも掲載 |

## 素材選定メモ

2026年12月11日に「いらすとや」の利用規定とFAQを確認しました。規定に「素材を主体としたコンテンツ・商品の再配布・販売」の制限があり、FAQでもイラスト自体またはイラストをメインとしたものの配布はできないとされているため、外部素材は採用していません。教材の線画は本サイト用に独自作図したもの、または本サイト用に画像生成して調整したものです。出典：https://www.irasutoya.com/p/terms.html ／ https://www.irasutoya.com/p/faq.html


## 2026-12-12 audit additions

The following original line art was generated for this project with OpenAI image generation and placed into the worksheets by the site author. No external assets or third-party licenses are involved: bubbles, fox, oni, pigeon, parrot, omelet, pillow-v2, cookie-v2, snowman-v2, snowplow, and picnic-scene. The picnic comparison uses one generated source image copied byte-for-byte as the base for both panels; five small added details are drawn on the B copy only and are listed in the worksheet answer key.


## 2026-12-12 全教材の絵柄統一

本更新で追加した題材線画（猫、あひる、あめ玉、本、うちわ、おさら、傘、車、まり、りんご、ふうせん、星、きのこ、とけい、靴、えんぴつ、かめ、くま、ふね、いちご、アイス、おにぎり、たこ、ひこうき、みかん、豆、ライオン、さる、えび、雪の結晶、いか、りす、タイヤ、こま、葉）は、OpenAI ImageGenで本サイト用に生成したオリジナル線画です。外部素材不使用。原画像を余白調整して `assets/illustrations/` に配置しています。

| 教材 | 適用 | 生成スクリプト／素材 |
|---|---|---|
| はじめの音でことばさがし | p.1〜10の全絵 | `scripts/build-first-sound-worksheet.py` と `assets/illustrations/` |
| ひらがな・カタカナさがし | p.1〜10の全絵 | `scripts/build-kana-search.py` と `assets/illustrations/` |
| すうじを かぞえよう | p.1〜10の全絵（既存のクッキーは保持） | `scripts/build-count-worksheets.py` と `assets/illustrations/` |
| 10のまとまり | p.1・7のりんご、p.9の花 | `scripts/build-number-bundles.py` |
| はっぱの小道めいろ | p.1の葉の飾り | `scripts/repair-audit-worksheets.py` と `assets/illustrations/leaf.png` |

既存の犬・牛・馬・椅子・泡・キツネ・オニ・ハト・オウム・オムレツ・枕・クッキー・雪だるま・除雪車・ピクニック場面・春夏ぬりえ・乗り物カードの承認済み素材は差し替えていません。第三者素材のクレジットはありません。

## 2026-12-12 はたらくくるま特集

バス、消防車、ごみ収集車の塗り絵は、ユーザーが2026-12-09にChatGPT ImageGenで作成した画像を使用しています。今回の特集用PDFは原画像の比率を保ち、A4縦のページ中央へ余白を確保して配置しました。外部素材・第三者素材は使っていません。ChatGPTの個人向け利用規約では、適用法令の範囲でユーザーがOutputを所有すると定めています（2026-01-01発効）：https://openai.com/policies/terms-of-use/ 。

| 素材 | 用途 | ファイル |
|---|---|---|
| やさしいまちのバスぬりえ | 特集ぬりえ1ページ目 | `assets/illustrations/working-vehicles/bus-coloring.png` |
| かわいい消防車のぬりえ | 特集ぬりえ2ページ目 | `assets/illustrations/working-vehicles/fire-engine-coloring.png` |
| にこにこごみ収集車のぬりえ | 特集ぬりえ3ページ目 | `assets/illustrations/working-vehicles/garbage-truck-coloring.png` |
