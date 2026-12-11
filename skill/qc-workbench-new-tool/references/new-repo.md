# 新しいツールのリポジトリに置くもの

新しい計算ツールのリポジトリを作るときに、最初の作業用ブランチで入れるもの。app-dev-workflow の `references/setup.md` が決めるもの（`SPEC.md`・`design/`・`CLAUDE.md`・`.claude/` のフック・Issue テンプレート・セキュリティの検査・`check-leaks.py`・`check-web.mjs`）はそちらに従う。ここには QC Workbench で足すもの・形が決まっているものだけを書く。

お手本は datum-dof（版番号と Release の形）と thermal-expansion-calc（英語版の形）。中身はこのファイルに写さないので、作るときはお手本の同じ名前のファイルを読んで合わせる。

## 公開するもの

| ファイル | 決まっていること |
|---|---|
| `index.html` | 左上・フッター・表示切替・head は DESIGN.md のとおり。フッターに版番号は出さない |
| `js/` | 計算の処理と画面の処理を分ける（計算のファイルはテストから読む） |
| `version.js` | 版番号のファイル。`self.VERSION = "x.y.z";` の 1 行だけにする。リポジトリの中で版番号を書くのはここだけ |
| `sw.js` | 先頭で `importScripts('./version.js')` を読み、キャッシュ名に `self.VERSION` を使う。`ASSETS` に公開するファイル（`version.js`・英語版・アイコン・manifest を含む）を全部入れる。字体は別のキャッシュに入れる |
| `manifest.webmanifest` | `id`・`start_url`・`scope` は `./`。`theme_color`・`background_color`・`short_name` は DESIGN.md の「色以外で合わせるところ」の節 |
| `icons/` | `icon-192.png`・`icon-512.png`・`icon-maskable-512.png`・`apple-touch-icon.png`。地の色は DESIGN.md のとおり。`tools/make_icons.py` で作る（手で作らない） |
| `en/`・`i18n/en.json`・`js/i18n.js`・`js/i18n-en.js` | 英語版。作り方は `references/english.md` |
| `og.png`・`og-en.png` | `tools/make_og.py` で作る（`references/images.md`） |

## 作るためのもの

| ファイル | 決まっていること |
|---|---|
| `tools/qcw_shot.py`・`tools/qcw_og.py` | このスキルの `assets/` のものをそのまま写す |
| `tools/screenshots.py`・`tools/make_og.py`・`tools/make_icons.py` | `references/images.md` の形 |
| `tools/make-en.js`・`tools/check-en.js`・`tools/i18n-scan.js` | `references/english.md` の形 |
| `tests/test.js` | 期待値は規格の表・公表例題・手計算から取る。実装と同じ式から作らない |
| `docs/development.md` | 開発メモ。計算の根拠（規格・資料）の節を置く（照合役が読む） |
| `docs/screenshots/` | README の画像。`tools/screenshots.py` で撮る |
| `fonts/` | 撮影用の字体（`references/images.md` の版）。リポジトリには入れず、`.gitignore` に書く |

## GitHub の設定と CI

| ファイル | 決まっていること |
|---|---|
| `.github/FUNDING.yml` | 中身は `buy_me_a_coffee: kotaooka` |
| `.github/ISSUE_TEMPLATE/standard.yml` | app-dev-workflow のテンプレートに加え、規格の改訂・廃止への対応の Issue（ラベル「規格改訂」）。よりどころの規格があるツールに置く |
| `.github/workflows/test.yml` | push と PR でテストを動かす |
| `.github/workflows/release.yml` | main へのマージで、`version.js` の版の Release が無ければ、タグと Release を作る。お手本は datum-dof。Claude はタグを作らない |

## CLAUDE.md に書くこと

app-dev-workflow のひな形に加え、次の節を置く。

- **push する前に**：CI と同じコマンド（`node tools/make-en.js`・`node tests/test.js` など）と、`python scripts/check-leaks.py .`。最後に「push の前に、qc-workbench-new-tool スキルの『push の前の確認』（`references/verify.md`）を行う」と書く。確認の手順そのものは写さない
- **公開ファイルを更新したとき**：公開ファイルを変えたら `version.js` を上げる。新しい公開ファイルは `sw.js` の `ASSETS` に足す。画面の文を変えたら英語版を作り直す
- **検算の原則**：このツールの期待値をどこから取るか（規格の表・公表例題）

## 公開したあとにユーザーに頼むこと

- GitHub Pages を main のルートから公開する設定（Claude が `gh api` で設定できないときは、手順を渡して頼む）
- ポータルに載せる（SKILL.md の「ツールを公開したら」）
