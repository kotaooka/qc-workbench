# 英語版の作り方

QC Workbench の計算ツールとポータルには英語版を置く（2 つのドリルとポータルに載せないアプリは日本語だけ）。URL・名前・文言・規格の書き方・head の規則は kotaooka/qc-workbench の `DESIGN.md` の「英語版」の章が決める。ここに書くのは作り方だけ。

お手本は `kotaooka/thermal-expansion-calc`（最初に英語版を作ったツール）。コードはこのファイルに写さないので、新しく作るときはそのリポジトリの同名のファイルを読んで合わせる。

## 考え方

- 日本語版（`index.html` と `js/`）が元。英語版の `en/index.html` はそこから生成し、手で直さない
- 訳は `i18n/en.json` の 1 つの辞書（日本語の文 → 英語の文）に集める。HTML の文も JS の文も同じ辞書を使う
- 訳を忘れたら止まる仕組みにする（生成のスクリプトとテストが落ちる）

## ファイル

| ファイル | 役目 |
|---|---|
| `i18n/en.json` | 訳の辞書。キーは画面に出る日本語の文そのもの。`{0}` などの差し込みの印は訳でも同じ数だけ使う |
| `tools/make-en.js` | `index.html` と辞書から `en/index.html` と `js/i18n-en.js`（`window.I18N_EN`）を作る。lang・canonical・og:url・og:locale・og:image（`og-en.png`）・ポータルへのリンク（`/qc-workbench/en/`）・言語のリンク（`日本語`）を英語版のものにし、相対パスに `../` を付け、JSON-LD の値を訳す。数値と単位の間の空白は改行しない空白（U+00A0）にする。訳の無い文があれば一覧を出して終了コード 1 |
| `js/i18n.js` | `I18N.t('日本語の文', 値…)`。`<html lang="en">` のときだけ辞書で置き換え、`{0}` に値を差し込む |
| `js/` の画面処理 | 画面に出る文をすべて `t()` で囲む。テンプレート文字列に日本語を直接書かず、`t('{0}℃のときの寸法', x)` の形にする。グラフの軸・凡例・ツールチップ・エラー・トースト・コピーする文・書き出すファイルの見出し・`aria-label`・`title` も対象。読み込むファイルの列名など、利用者のデータを解釈する文字列は訳さない |
| `en/manifest.webmanifest` | `make-en.js` が `manifest.webmanifest` と辞書から作る英語版の manifest（name・description を訳し、short_name は分野の短い語（DESIGN.md の「色以外で合わせるところ」の節）を直接書き、`lang: "en"`、`id`・`start_url`・`scope` は `./`、アイコンは `../icons/…`）。英語版の `<link rel="manifest">` はこれを指す。`sw.js` の `ASSETS` にも入れる |
| `tools/i18n-scan.js` | JS の文字列から日本語を含むものを集める（テストが使う） |
| `tools/check-en.js` | Playwright で、日本語版と英語版に同じ入力（正常・境界・不正）を入れて数値が一致すること、全部の選択肢・モード・ボタンの後で英語版に日本語が残らないこと、言語のリンク、コンソールのエラーが無いことを確かめる |
| `sw.js` | 英語版のファイル（`./en/`・`./en/index.html`・`./js/i18n-en.js`・`./js/i18n.js`）を `ASSETS` に入れ、ナビゲーションは日本語版と英語版で別のキャッシュのキーにする |
| `README.en.md`・`docs/screenshots/en-*.png`・`og-en.png` | 6.7 の形の英語の README と、英語版の画面の画像。`tools/screenshots.py` と `tools/make_og.py --en` で作る |

`src/` から `docs/` を作るツール（stackup-calc）は、`tools/build.py` で英語版も作るなど、同じ考え方でそのツールに合う形にする。

## テスト（`tests/test.js` に足す）

1. 辞書に訳の無い文が無い（`make-en.js` の `missing` が空）
2. `en/index.html` が生成の結果と一致する
3. `js/i18n-en.js` が生成の結果と一致する
4. 英語版の画面の文（スクリプト・スタイル・コメントの外）と属性に日本語が残らない（`日本語` のリンクは除く）
5. JS のテンプレート文字列の、`${}` の外に日本語が無い
6. JS の日本語の文がすべて辞書にある
7. 辞書に使っていない訳が無い
8. 訳に日本語が無く、`{0}` などの印の数が元の文と一致する
9. `I18N.t` が差し込みと、辞書に無い文をそのまま返すことを正しく行う

## 作るとき・直すときの手順

1. 日本語版の文を変えたら、`i18n/en.json` に訳を足して `node tools/make-en.js` を実行する
2. `node tests/test.js` と `node tools/check-en.js` を通す
3. 見た目か文を変えたら、英語版のスクリーンショットと `og-en.png` も撮り直す
4. 新しいツールを公開したら、ポータルの `index.html` の項目に `en: true` を書き、ポータルの `i18n/en.json` に名前・説明・札の訳を足す。ルートのリポジトリの `pages.json` でそのページを `"en": true` にしてサイトマップを作り直す（kotaooka/qc-workbench の `CLAUDE.md`・README の「ツールを追加するとき」）
