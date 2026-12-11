---
name: qc-workbench-new-tool
description: QC Workbench（kotaooka.github.io/qc-workbench）に載せる Web ツール（cpk-calc・msa-calc・stackup-calc などの計算ツール、qc2-drill・gdt-drill）を新しく作る・機能を足す・直す・リリースする・スクリーンショットや og 画像を作り直すときに使う。「品質管理の計算ツールを作りたい」「〇〇-calc を直して」でも使う。進め方は app-dev-workflow に従い、見た目・言葉づかい・README・リポジトリの形は QC Workbench の DESIGN.md にそろえ、作ったツールはポータルに載せる。
---

# QC Workbench のツール

進め方は app-dev-workflow に従う。見た目と言葉づかいは、kotaooka/qc-workbench の `DESIGN.md` が決めている部分をそのまま使い、app-dev-workflow の決まりより優先する。値はこのファイルに写さず、作業のたびに DESIGN.md を読む（DESIGN.md が直されても食い違わないように）。

## 対象のリポジトリ

ポータル（kotaooka/qc-workbench の `index.html`）の `tools` 配列に載っているツールが対象。いまは次の 18 個。一覧はポータルが正なので、食い違ったらポータルに従う。

- 計算ツール：cantilever-calc・clamp-calc・cpk-calc・datum-dof・deltae-calc・doe-calc・fit-calc・gentol-calc・logit-calc・msa-calc・sampling-calc・stackup-calc・tape-warp-calc・thermal-expansion-calc・torque-calc・triangle-calc
- ドリル：qc2-drill・gdt-drill

これから作ってポータルに載せるツールも対象。ポータルに載せていないアプリのうち、DESIGN.md の冒頭で「全章に従う」とされているものも、見た目と言葉づかいはこのスキルに従う。

## DESIGN.md の読み方

- qc-workbench のリポジトリで作業しているときは、手元の `DESIGN.md` を読む
- ほかのリポジトリでは、main の最新を `gh api -H "Accept: application/vnd.github.raw" repos/kotaooka/qc-workbench/contents/DESIGN.md` で読む。手元にある qc-workbench の複製は古いことがあるので使わない
- 読めないとき（`gh` が無い・ログインしていない・通信できない）は、記憶や古い写しで進めない。ユーザーに伝えて止まる
- DESIGN.md の場所は、章・節の名前で指す（このスキルでは番号を使わない。番号は節を足すと変わるため）

## DESIGN.md で決まっていること（選び直さない）

- **色**（「色」の章）：基本色・判定色・系列色、ダークモードの書き方、`theme-color` と manifest、表示切替の保存キー（「色以外で合わせるところ」の節）。表に無い意味の色が要るときだけツールの中で足し、DESIGN.md の「ツール固有の色」の節に書き足す
- **字体**（「字体」の章）：画面の文字と数値の字体は決まっている。書体の候補は出さない
- **言葉づかい**（「言葉づかい」の章）：ツール名とリポジトリ名、画面の文言、和文と英数字の間、`<title>` と `og:title`、データの扱いの書き方。app-dev-workflow の文言の決まりと違うところは DESIGN.md に従う
- **README**（「README の構成」の節）：先頭のブロックと `##` の見出しの組み方は DESIGN.md のとおりにし、見出しを足さない。app-dev-workflow の README の決まりより優先する。英語の `README.en.md` は「英語版」の章の「フッター・README・データの扱い」の節
- **英語版**（「英語版」の章）：URL は `/en/`、英語名、title の形、文言、規格の書き方（ISO を並べる条件）、検索エンジン向けの head
- **フッター**（「フッターと支援リンク」の章）：決まった項目だけを置く。リポジトリへのリンクはフッターの「GitHub」で満たす。画面に版番号は出さない（app-dev-workflow の既定の「バージョン情報とリンク」より優先。版番号は `version.js` で管理し、main へのマージで Release を作る。`references/new-repo.md`）。新しいリポジトリには `.github/FUNDING.yml` を置く
- **配置**（「画面の配置」の章）：左上の `QC Workbench › ツール名`（「名前」の節）、本文の最大幅、スマホ幅でも主な結果がスクロールせずに見えること、表示切替

## コードの書き方

コードの中にコメントは書かない（app-dev-workflow と同じ。QC Workbench でも例外を作らない）。共通部分の目印のような注釈も書かず、共通部分はファイルを分けて示す。

## リポジトリの形

ルートの `index.html` と `js/` をビルドせずに公開する。スクリーンショットは `docs/screenshots/`、開発メモは `docs/development.md`。ページを 1 ファイルにまとめる必要があるもの（Android に同梱するドリル、エンジンを Web Worker に渡す stackup-calc）だけ、`src/` から `tools/build.py` で `docs/index.html` を作って `docs/` を公開する。

新しいツールのリポジトリに最初に入れるもの（版番号のファイル `version.js`・`sw.js`・manifest・アイコン・英語版・撮影の共通部分・`FUNDING.yml`・`release.yml`・`CLAUDE.md` の節）は `references/new-repo.md`。app-dev-workflow の `references/setup.md` が決めるものは、そちらのとおりに入れる。

## push の前の確認

QC Workbench のツール（計算ツール・2 つのドリル）では、push の前に `references/verify.md` の手順を必ず行う。そのリポジトリの `CLAUDE.md` の「push する前に」のコマンドに加え、sw.js の更新漏れ・README の記載・スクリーンショットと og 画像を確かめ、計算や規格の表・期待値を変えたときは `references/standard-checker.md` を別のエージェントに渡して照合させる。各リポジトリに確認の手順や照合役の写しを置かない。

## 英語版

計算ツールには英語版（`/en/`）を必ず置く（2 つのドリルは日本語だけ）。新しいツールは日本語版と同じ PR で英語版も作る。名前・文言・規格の書き方・head は DESIGN.md の「英語版」の章、作り方（訳の辞書・生成のスクリプト・テスト）は `references/english.md`。

## スクリーンショットと og 画像

`docs/screenshots/` は `tools/screenshots.py`、og 画像は `tools/make_og.py` で作る（手で作らない）。共通部分はこのスキルの `assets/qcw_shot.py`・`assets/qcw_og.py` を `tools/` にそのまま写して使う。用意するもの・スクリプトの形・撮り直す時機は `references/images.md`。Python は 3.11 以上を使う。

## app-dev-workflow の手順の読み替え

### 作業の種類

- 画面 1 つの計算ツールを新しく作るときは、app-dev-workflow の「小さな新規作成」で進める。タブで切り替える画面も 1 つに数え、表示の切り替え（`qc-workbench-theme`）の保存は「データを保存する」に数えない。入力やデータを保存する、ページを分けるときは新規作成で進める
- 小さな変更・不具合修正でも、push の前の確認（`references/verify.md`）は行う。各項目は「〜を変えたとき」に当たるものだけを確かめ、当たらないものは「該当なし」にする。app-dev-workflow の小さな変更の「関係する検査だけ」は、この意味で読む
- 計算・規格の表・判定の境界・テストの期待値を変えたときは、小さな変更・不具合修正でも規格の照合（`references/standard-checker.md`）を別のエージェントに任せる。app-dev-workflow の「小さな変更ではレビューをしない」「小さな変更・不具合修正はサブエージェントに任せない」より優先する（誤った値を出すのがいちばんの害なので）。照合は差分のレビューとは別のもので、小さな変更で `code-review` を行わないのは app-dev-workflow のまま

### インタビューで聞かないこと

次は決まっているので聞かない。仕様書には書くが、「置いた仮定」には入れない。

- **動かす環境**：PC とスマホのブラウザ。Service Worker（`sw.js`）でオフラインでも動く
- **技術**：ビルドしない HTML・CSS・JavaScript（上の「リポジトリの形」）。テストは Node で動かす。技術の候補は出さず、`references/stack.md` も読まない
- **表現の強さ**：既存のツール（例：`cpk-calc`）の画面を開いて、同じ程度の飾りと密度にそろえる。画面の目的は「操作する」（app-dev-workflow の design.md の「表現の強さ」の章）
- **配布**：公開リポジトリ・MIT・GitHub Pages で公開し、ポータルに載せる。計算ツールは英語版も作る。利用者の業務のデータは画面で読むだけでリポジトリに入らないので、公開にしてよい。テストとサンプルのデータは架空の値にする
- **外部への送信**：Google Fonts の読み込みだけ。入力したデータは端末の外に送らない。README の書き方は DESIGN.md の「データの扱いの書き方」の節と「字体」の章（Google Fonts の一文）
- **リポジトリ名**：DESIGN.md の「名前」の形で Claude が案を出し、仕様書の合意のときに確かめる（聞くのではなく、案を見せる）

聞くのは、目的・機能・入力と結果・正しさの基準（よりどころの規格と版・表番号、照合に使う公表例題）・既定の値の出典。

### デザイン案とアイコン案

- 色と字体は DESIGN.md で決まっているので、案どうしで変えるのは配置（入力と結果の並べ方、主な結果の見せ方）と見せ場だけにする。書体の見本や候補は添えない
- 小さな新規作成では、デザイン案を 1 つ（スマホ幅・PC 幅のライト・ダーク）とアイコン案を 1 つ見せて OK をもらう。新規作成では app-dev-workflow のとおり 3 つずつ
- アイコン・og 画像の地の色は DESIGN.md の「色以外で合わせるところ」の節のとおり。案どうしで変えるのは図柄だけ

## ツールを公開したら

新しいツールは、公開したら QC Workbench のポータルに載せる。手順は kotaooka/qc-workbench の `CLAUDE.md` の「新しいツールを載せるとき」。ポータルの文言は DESIGN.md の「説明文」の節、図は「画面の配置」の章。ツールとは別のリポジトリなので、作業用ブランチと PR も別に作り、リリース前の確認でユーザーの OK をもらってからマージする。
