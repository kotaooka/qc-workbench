# 英語版と検索対策（SEO）

## 目的
- QC Workbench のポータルと計算ツール 15 本を、英語でも使えるようにする
- 日本語版・英語版とも、Google の検索結果に出るようにする

## 決めたこと（ユーザーへの確認済み）
| 項目 | 決定 |
|---|---|
| 範囲 | ポータルと計算ツール 15 本。ドリル 2 本（qc2-drill・gdt-drill）は日本語のまま |
| 英語のページ | 別の URL（`<ツール>/en/`）。日本語版と英語版を hreflang で結ぶ |
| 言語の切り替え | 自動で飛ばさない。ヘッダーに「English」／「日本語」のリンクを置く |
| 規格の表記 | 「JIS B 0401 (ISO 286)」のように、対応する ISO があれば並べて書く。対応は規格の照合役が出典で確かめる。計算の中身は変えない |
| README | 英語の `README.en.md` を足し、`README.md` と互いにリンクする |
| ルート | `kotaooka/kotaooka.github.io` を新しく作り、`https://kotaooka.github.io/` を 404 でなくする |

## 今の問題（調べた結果）
- `https://kotaooka.github.io/` が 404。`kotaooka.github.io` リポジトリを `qc-workbench` に名前変更したため、ルートにページ・`robots.txt`・Google の確認ファイルが無い
- サイトマップは `/qc-workbench/sitemap.xml` にあり、別のフォルダ（各ツール）の URL を並べている。Google は、ルートで所有者確認したプロパティから送られたとき以外、サイトマップの置き場所より上や横の URL を受け付けない
- 各ページは `lang="ja"` と canonical はあるが、構造化データ（JSON-LD）と hreflang が無い

## やること

### 1. ルートのリポジトリ（検索対策の土台）
- `kotaooka/kotaooka.github.io` を作る（古い名前から `qc-workbench` への GitHub の転送は切れる）
- 置くもの：
  - `index.html`：ポータルへ案内するページ（`<meta http-equiv="refresh">` で `/qc-workbench/` へ。canonical はポータル）
  - `robots.txt`：全部を許可し、`Sitemap: https://kotaooka.github.io/sitemap.xml`
  - `sitemap.xml`：ポータルと 15 本の日本語版・英語版。各 url に `xhtml:link rel="alternate" hreflang` を書く
  - `googlede6a9549483e5636.html`：Search Console の確認ファイル（いまポータルにあるものと同じ。ポータルの方も消さずに残す）
- サイトマップはルートの 1 か所にまとめ、`qc-workbench/sitemap.xml` は消す。ポータルの `CLAUDE.md`「新しいツールを載せるとき」の手順も直す
- ユーザーの作業：Search Console で `https://kotaooka.github.io/` のプロパティの所有者確認が通っていることを見て、`sitemap.xml` を送信する（手順は案内する）

### 2. 共通の決まり（qc-workbench）
- `DESIGN.md` に英語の章を足す：ツールの英語名、`<title>` の形（例「Cpk Calculator | Process Capability Index Cpk, Ppk」）、画面の文言の書き方、数値と単位、フッター、言語リンクの位置、README.en.md の構成
- 各ツールの英語名と、規格の JIS と ISO の対応の表を DESIGN.md に置く（全ツールで同じ書き方にするため）
- 検索対策の決まり：両方の版に canonical（自分自身）、hreflang（ja・en・x-default＝日本語版）、`og:locale`、JSON-LD（`WebApplication`：名前・説明・URL・言語・無料）
- qc-workbench-new-tool スキルを直す：新しいツールは英語版も作る。push の前の確認（verify.md）に英語版の確認を足す

### 3. ツールの英語版の作り方（全ツール共通）
ビルドせずに公開する形を保つ。英語版のページはスクリプトで日本語版から作り、生成したファイルもコミットする。
- **画面の文字（HTML）**：`i18n/en.json` に「日本語の文 → 英語の文」の対応を書く。`tools/make_en.py` が `index.html` の文字と属性（`title`・`aria-label`・`placeholder`・`alt`・meta）を置き換え、`lang="en"`・パス（`../js/` など）・canonical・hreflang・og を直して `en/index.html` を書く
- **JS の中の文（結果の文・注意・エラー）**：`js/i18n.js` に `t('日本語の文')` を置き、`<html lang>` が `en` なら `i18n/en.json` と同じ対応から英語を返す。文の中の数値は `t('{0}℃から…', x)` の形で差し込む
- **解説（`docs/explanation.md` などを画面に出すもの）**：`docs/explanation.en.md` を別に置く
- **テスト**（`node tests/test.js` に足す。CI で落ちる）：
  - `en/index.html` が `make_en.py` の出力と一致する（作り直し忘れを防ぐ）
  - `en/index.html` と英語で動かしたときの JS の文に、日本語の文字が残っていない（言語リンクの「日本語」だけは許す）
  - `t()` で呼ぶ文が全部 `i18n/en.json` にあり、使っていない対応が残っていない
- 入力の保存（localStorage）は日英で共有する。表示切替のキー `qc-workbench-theme` も共通
- `sw.js`：`ASSETS` に `en/index.html`・`js/i18n.js`・`i18n/en.json` を足し、`VERSION` を上げる
- `manifest.webmanifest` は日本語のまま 1 つ（英語版の `start_url` は持たない）
- スクリーンショットと og 画像：英語版の `docs/screenshots/en-*.png` と `og-en.png` を作る（`tools/screenshots.py`・`tools/make_og.py` に言語の引数を足す）
- stackup-calc は `src/` から `docs/` を作る形なので、`tools/build.py` が日本語版と英語版の両方を作るようにする

### 4. 進める順
1. ルートのリポジトリと、サイトマップをルートへ移すこと（ツールの英語版を待たずに出せる）
2. DESIGN.md の英語の章・英語名と規格の対応の表・スキルの直し
3. **試作**：thermal-expansion-calc（文が少なく、作り方を固めやすい）とポータルの英語版。ユーザーが見て、作り方・訳の調子を決める
4. 残りの 14 本に広げる。リポジトリが別なので、ツールごとに別のエージェントに任せ、同時に動かすのは 3 本まで。各ツールで PR を作り、照合・レビューのあと、ユーザーの OK をもらってマージする（何本かずつまとめて見せる）
5. ルートのサイトマップに英語版を足し、Search Console で送信し直す

## 完了の条件と確かめ方
| 条件 | 確かめ方 |
|---|---|
| `https://kotaooka.github.io/` が 200 でポータルへ案内し、`robots.txt` と `sitemap.xml` が出る | curl |
| サイトマップの全 URL が 200 で、日英の組が hreflang で結ばれている | サイトマップを読んで全 URL を取るスクリプト |
| ポータルと 15 本に `/en/` があり、日本語の文字が残っていない（言語リンクを除く） | 各リポジトリのテスト、公開後に全ページを取るスクリプト |
| 英語版で計算すると、日本語版と同じ入力で同じ数値が出る | 各ツールで、同じ入力を日英のページに入れて結果を比べるテスト（Playwright） |
| 各ページに canonical・hreflang（ja・en・x-default）・`og:locale`・JSON-LD があり、JSON-LD が読める | 全ページを取るスクリプト |
| 規格の JIS と ISO の対応が出典と合う | 規格の照合役のエージェント |
| 英語版の画面が崩れない（320〜1280px、ライト・ダーク） | 各ツールの `check-web.mjs` とスクリーンショット |
| Search Console でサイトマップが「成功」になる | ユーザーが Search Console で見る（未確認として報告し、手順を添える） |

## やらないこと
- ドリル 2 本の英語化
- ブラウザの言語による自動の切り替え
- 計算・規格の表の中身の変更（英語版でも JIS の表を使う。ISO と値が違う規格があれば、注意として書く）
- 英語以外の言語

## 仮定
- 訳は Claude が作る。専門用語は ISO・ASTM などの英語の規格の言い方に合わせ、迷う語は DESIGN.md の英語の章の用語表で決める
- 検索の順位は保証できない。Google に読まれる・正しく理解される状態にするところまでをこの作業の範囲とする
