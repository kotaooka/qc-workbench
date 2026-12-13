# QC Workbench のデザイン規則

QC Workbench（このサイト）と、そこに載せるツールの見た目と言葉づかいをそろえるための規則。ポータルに載せていない自作アプリのうち、三点照合ゲームは計算ツールと同じ作りなので全章に従う（左上の表示だけは 3.1 の例外）。こっそりネコと地方競馬データ収集（Android 版）は、色（1.4 に書いた独自の配色）と支援リンクの規則だけに従う。Amazon注文履歴アナライザー・自動車ローン計算機・PDF圧縮はポータルに載せず、画面の左上に `QC Workbench ›` を出さない（3.1・5 章の例外）。GitHub のプロフィール README（`kotaooka/kotaooka`）は、リンク集（`kotaooka/links`）とトーンをそろえ、支援リンク（4 章）の規則だけに従う。色は 1.4 に書いたリンク集と同じ配色、字体はリンク集と同じ Unbounded・Manrope（画像の中では字形を線で描き、和文は閲覧する端末の字体）、見出し・ラベルは英語にする。それ以外は全章に従う。
新しいツールを作るとき、既存のツールの色や文言を変えるときはこれに合わせる。

このファイルに書くのは、画面・README・ポータルなど**人の目に触れるもの**の規則だけ。ファイル構成・sw.js・テスト・コミットなど実装の手順はここに書かない（各リポジトリの CLAUDE.md と作業手順で管理する）。

- 共通 CSS ファイルにはまとめない。各ツールの `:root` に同じ値を書く（ツールを単体で配布・PWA 化できるようにするため）
- 値を変えるときは、このファイルを先に直してから全ツールに反映する

## 1. 色

### 1.1 基本色（全ツール共通・必須）

| 変数 | ライト | ダーク | 意味・使いどころ |
|---|---|---|---|
| `--bg` | `#eef1f4` | `#11161b` | ページの背景 |
| `--surface` | `#ffffff` | `#19212a` | カード・入力欄・表の面（ポータルでは `--panel`） |
| `--ink` | `#15212c` | `#e6ecf2` | 本文・入力した値 |
| `--ink2` | `#475563` | `#a9b5c1` | 説明文・補助の文 |
| `--muted` | `#5e6a77` | `#7d8996` | 注記・単位・規格タグなど控えめな文字 |
| `--line` | `#d5dce3` | `#2b3641` | 罫線・枠線 |
| `--grid` | `#e4e9ee` | `#253039` | グラフや作図の方眼 |
| `--accent` | `#1d5c96` | `#6ba6df` | 操作できるもの（選択中のタブ・ボタン・リンク）、グラフの主系列 |
| `--accent-ink` | `#ffffff` | `#0d1620` | `--accent` を背景にしたときの文字 |
| `--accent-weak` | `#e1ebf5` | `#1c2f43` | 選択中の行・強調の淡い背景 |

文字の色は、置く地（`--bg`・`--surface`・`--accent-weak`・判定色の淡い背景）の上で、コントラスト比 4.5:1 以上（WCAG 2.2 AA の本文の基準）にする。`--muted` のライトは地 `#eef1f4` で 4.87:1、白で 5.52:1、`--accent-weak` で 4.58:1（以前の `#74818e` は地で 3.51:1 しかなかった）。ダークの `--muted` は `--bg` で 5.10:1、`--surface` で 4.56:1 で、淡い背景（`--accent-weak` や判定色の `-weak`）の上では 4.5:1 に届かないので、そこに置く控えめな文字は `--ink2` にする。

### 1.2 判定色（判定や状態を出すツールで使う）

判定は色だけで伝えない。記号（◎ ○ △ ✕、! ×）か文字を必ず添える。

| 変数 | ライト | ダーク | 意味 |
|---|---|---|---|
| `--ok` / `--ok-weak` | `#17703a` / `#e2f2e7` | `#57c483` / `#163222` | 最上位の合格（◎ 非常に良好）、有意差なし、保存できた、端末内で処理する旨 |
| `--good` / `--good-weak` | `#3f7d1e` / `#edf5df` | `#9ccc65` / `#23301a` | 合格の下の段（○ 良好）。4 段階で判定するときだけ使う |
| `--warn` / `--warn-weak` | `#8a5300` / `#f8ecd9` | `#e3a84e` / `#36280f` | 要注意（△）、計算ログの注意（!） |
| `--ng` / `--ng-weak` | `#ad2a22` / `#f8e4e2` | `#f07a70` / `#3a1c1a` | 不合格（✕）、有意差あり、入力の誤り、エラー（×）、消去など取り消せない操作 |

### 1.3 系列色（グラフで複数系列を区別するとき）

| 変数 | ライト | ダーク | 用途 |
|---|---|---|---|
| `--s1` | `#2a78d6` | `#3987e5` | 第 1 系列 |
| `--s2` | `#eb6834` | `#d95926` | 第 2 系列 |
| `--s3` | `#1baf7a` | `#199e70` | 第 3 系列 |
| `--s4` | `#8c5bd6` | `#a07ae0` | 第 4 系列 |

系列色は線・点・塗りに使い、本文の文字色には使わない（明るい背景でのコントラストが足りない）。

### 1.4 ツール固有の色

上の表にない意味を持たせるときだけ、ツールの中で変数を足してよい。足したらここに書く。

| ツール | 変数 | ライト | ダーク | 意味 |
|---|---|---|---|---|
| 三角形計算機 | `--calc` / `--calc-weak` | `#b4441f` / `#f6e3db` | `#f0a07a` / `#3d2a22` | 計算で出した値（入れた値は `--ink`） |
| 色差計算機 | `--c1`〜`--c5`、`--q1`〜`--q4` | （ツール内を参照） | | 試料の色分け、角度の色分け |
| 公差積み上げ計算 | `--bar2` | `#94a3b8` | `#64748b` | 寄与の図の第 2 系列（ワーストケースの割合、累積の帯） |
| QC2級ドリル | `--accent` / `--accent-weak` | `#1d5c7a` / `#e2eef3` | `#72b6d6` / `#1b3340` | アクセント色 |
| QC2級ドリル | `--paper` / `--grid` | `#f3f6f5` / 方眼 | `#10171b` / 方眼 | ページの背景（`--bg` の代わり）と、背景の方眼 |
| 幾何公差ドリル | `--accent` / `--accent-weak` | `#3d4a9e` / `#e6e8f6` | `#9aa6f0` / `#232846` | アクセント色 |
| 幾何公差ドリル | `--paper` / `--grid` | `#f4f5f9` / 方眼 | `#10121a` / 方眼 | ページの背景（`--bg` の代わり）と、背景の方眼 |
| データム自由度ビューア | `--part` | `#c3ccd6` | `#5d6a78` | 3Dの図の部品の面 |
| データム自由度ビューア | `--s1`・`--s2`・`--s3`・`--s4`（系列色の流用） | 1.3 のまま | 1.3 のまま | 3Dの図のデータム A・B・C の面（線・半透明の塗り）と、公差域。文字には使わず、データムの文字は枠の色だけに使う |
| 2 つのドリル | `--streak` | `#a86a12` | `#e0a84a` | 連続記録・星・実績の琥珀（要注意の `--warn` とは別） |
| 地方競馬データ収集（Android版） | 基本色（`--bg`〜`--accent-weak`） | 砂 `#f2ebdf`・内馬場の緑 `#1f5f3f` | ナイター `#12100e`・照明の琥珀 `#f0a83a` | QC の計算ツールではない Android アプリなので、計算ツールの青系にそろえず地方競馬に寄せる。値は `keiba-scraper/android/app/src/main/assets/ui.html` の `:root`。判定色はこのファイルの値のまま |
| 地方競馬データ収集（Android版） | `--board` / `--board-ink` | `#17130f` / `#ffb43c` | 同左 | レース番号の電光掲示板ふうの地と文字（ライト・ダーク共通） |
| 地方競馬データ収集（Android版） | `--rail` / `--rail-post` | `#ffffff` / `#b9a98f` | `#e9e2d4` / `#5a4e40` | 見出しの飾りの埒（らち）と支柱 |
| 三点照合ゲーム | `--paper`・`--kraft`・`--label`・`--redbox`・`--mat`・`--belt-a/b`・`--stage-bg` ほか | （ツール内を参照） | 同左 | 帳票の紙・段ボール・止める箱・コンベアなど実物の色。テーマに関係なく同じにする |
| こっそりネコ | `--bg`・`--org`・`--brn`・`--teal`・`--yel`・`--red` ほか | `#fff3df`・`#ff8a3d` など（ツール内を参照） | なし | ゲームなので計算ツールの青系にそろえない独自の配色。ダークモードと判定色はなく、theme-color は `#ff8a3d` の 1 本 |
| GitHub のプロフィール README | `scripts/neon.mjs` の `C`：`night`（地）・`text`・`muted`・`magenta`・`cyan`・`violet`・`yellow`・`green` | ダークのみ | 地 `#070514`・文字 `#f2eeff`・控えめな文字 `#b3abd6`・マゼンタ `#ff3dcb`・シアン `#3df5ff`・バイオレット `#a99cff`・イエロー `#ffd23d`・グリーン `#5bff9e`。カードは `rgba(20,12,50,.62)` と白 8% の枠線 | リンク集（kotaooka.github.io/links）とトーンをそろえるため、リンク集と同じ夜空とネオンの配色にする。ライトテーマは持たない（リンク集と同じ） |

2 つのドリルは UI が同じなので、どちらを開いているか見分けられるように、背景色とアクセント色（とそこから作る色）だけをわざと変えている。計算ツールの青系にはそろえない。それ以外の基本色・判定色・字体は上の規則どおり。ドリルでは面を `--card`（= `--surface`）と呼ぶ。

### 1.5 色以外で合わせるところ

- `<meta name="theme-color">` はライト `#1d5c96`、ダーク `#11161b` の 2 本を `media` 付きで置く
- PWA の manifest は `theme_color: #1d5c96`、`background_color: #eef1f4`
- 英語版の manifest の `short_name`（ホーム画面のアイコンの下の名前）は辞書で訳さず、分野の短い語を 12 字以内で書く：Cpk・MSA・DOE・Logistic・Sampling・Thermal・Stack-up・Gen. Tol.・Fits・Triangle・Torque・Clamp・ΔE・Datum DOF・Tape Warp
- アプリアイコン・ファビコン・og 画像の地の色は `#1d5c96`（og 画像は下に向けて少し暗くしてよい）
- ダークモードは `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {…} }` と `:root[data-theme="dark"] {…}` の両方に同じ値を書く
- 表示切替（自動・ライト・ダーク）の保存キーは全ツール共通の `qc-workbench-theme`
- 色を変えたら `sw.js` の `VERSION` を上げ、README のスクリーンショットを撮り直す
- 2 つのドリルの例外：`theme-color` のライトはアクセント色、ダークは背景色（`--paper`）。manifest の `theme_color` はアクセント色、`background_color` は背景色。アプリアイコン・ファビコンの地の色はアクセント色

## 2. 字体

- 画面の文字は `BIZ UDPGothic`（400・700）、数値は `IBM Plex Mono`（500）。Google Fonts から読む
- `--f-ui: "BIZ UDPGothic", "Hiragino Sans", "Yu Gothic UI", "Meiryo", system-ui, sans-serif;`
- `--f-num: "IBM Plex Mono", ui-monospace, "Consolas", monospace;`
- 数値の字体の箇所に和文が混ざるツール（2 つのドリル）は、`"IBM Plex Mono"` の次に `"BIZ UDPGothic"` を入れる
- Google Fonts から読むので、README のデータの扱いの行（3.6）の次に「画面の字体（BIZ UDPゴシック・IBM Plex Mono）は Google Fonts から読み込むため、開いたときに Google のサーバーへ接続します」と書く
- 通信がない状態でも同じ字体で表示する（字体をオフライン用に保存する）
- Google Fonts は `display=optional` で読む（`&display=optional`）。`swap` は字体が届いた瞬間に文字の幅が変わり、画面がずれる（CLS が悪くなる）。初めて開いたときに間に合わなければ端末の字体のまま表示し、2 回目からは保存した字体で出る

## 3. 言葉づかい（トンマナ）

### 3.1 名前

- ツール名は日本語の名詞で、何をするかが分かる名前にする（例：工程能力解析、抜取検査計算機、三角形計算機）
- リポジトリ名は英小文字とハイフン（例：`cpk-calc`）。README の見出しは `<h1>日本語名（リポジトリ名）</h1>`（3.7 の先頭のブロックの中に置く）
- 画面の左上は `QC Workbench › ツール名`。`QC Workbench` はこのサイトへのリンク（b は小文字）
  - 例外：2 つのドリルと三点照合ゲームは左上に出さない。ドリルは設定の画面にこのサイトへのリンクを置く

### 3.2 説明文

- GitHub のリポジトリ説明は短く、和文と英数字の間に空白を入れない（3.3）。品質管理のツール・問題集・ゲームには「品質管理のための」を入れる。ポータル外の品質管理と関係ないもの（PDF圧縮・自動車ローン計算機・yt-dlpランチャー・こっそりネコ・地方競馬データ収集）には入れない
- ポータルのカードの説明は、できることを読点でつなぎ、体言止めでよい。文の区切りには句点を使うが、最後の句点は付けない。「〜も」で文を終えない（「〜の計算」「〜を評価」「〜にも対応」のように、何をするかで終える）
- ポータルの見出しの下の一文、端末内で処理する旨の表示、グループの注記も、最後の句点は付けない
- 規格・手法のタグ（`std`）は 2〜3 個。正式な規格番号か、手法名を短く
- タグの中で別の指標・手法を並べるときは「 / 」（前後に半角空白）で区切る。「・」は 1 つの言葉の中だけに使う（例：`Cp / Cpk`、`一括 / ZIP`、`正弦・余弦定理`）
- ポータルには、自己紹介・アーカイブしたツール・各ツールの版や検証状況を載せない（ポータルは入口なので）
- README の書き方は 3.7

### 3.3 和文と英数字の間

- 画面の文言では、和文と英数字（ギリシャ文字を含む）の間に空白を手で入れない（例：`CSVの測定データ`、`2段階設計`、`Android版`）
- すき間は CSS の `text-autospace: normal` で約 1/8 字あける。`body` に指定する。対応していないブラウザでは詰まって表示されるが、崩れはしない
- 2026-11-13 に全ツールへ反映済み

### 3.4 画面の文言

- 文は「です・ます」で書く。頼むときは「〜してください」。感嘆符は使わない
- 実行ボタンは何が起きるかを動詞で書く（例：「解析する」「比較する」「例を入れる」）
- 注意や判定の理由は、何が起きていて、どう見ればよいかまで書く（例：「〜が 5 未満なので、〜は目安として見てください。」）
- 入力をまとめて消すボタンは「入力を消す」。一部だけ消すときは対象を書く（例：「データを消す」「一覧を消す」）。「クリア」「消去」はボタンに使わない（ドリルのステージの「クリア」や電卓の C キーは別の意味なのでそのまま）

### 3.5 ページのタイトル（`<title>` と `og:title`）

- 検索結果に出る名前なので、画面のツール名（h1）とは分けて考える。h1 は 3.1 の短い名前のまま
- 形は `検索される一般名＋計算ツール（または計算機）｜主な機能 3〜4 個`。機能は「・」でつなぐ（例：`測定システム解析（MSA）計算ツール｜ゲージR&R・偏り・直線性・κ`）
- 先頭には、使う人が実際に検索する言葉を置く。造語や言い換え（例：旧名の「色差累積ビューア」「2値データの要因解析」）ではなく、手法名・規格の一般名（「色差（ΔE）」「ロジスティック回帰」）にする。略語は括弧で添える
- 長さは全角 30〜34 字程度まで。それより後ろは検索結果で切れることがあるので、大事な言葉を前に置く
- 和文と英数字の間に空白を入れない（3.3）。つなぎが不自然なら「の」や括弧を使う（例：`実験計画法の計算ツール`、`工程能力指数（Cp・Cpk）計算ツール`）
- `<title>` と `og:title` は同じ文字列にする
- 「無料」「インストール不要」は、ほかのツールとの違いになる場合だけタイトルに入れる。それ以外は description に書く
- タイトルを変えたら `sw.js` の `VERSION` を上げる

### 3.6 データの扱いの書き方

- 言うことは「入力したデータやファイルを、この端末の外に送らない」の 1 つに絞る。「外部」「送信」より平易な「この端末の外」「送りません」を使う
- 「アップロード」は使わない（ファイルはブラウザで読み込むだけで、サーバーには上げていない）。「数値」と限らず「データ」と書く
- ポータル：`入力したデータやファイルは、この端末の外に送りません`（最後の句点は付けない）
- 計算ツールの README：先頭のブロック（3.7）の後の箇条書きの 1 行目に `**入力したデータやファイルは、この端末の外に送りません**。計算はすべてブラウザの中で行います`。ファイルを読むツールは「ファイルの読み込みと計算は」とする。次の行に Google Fonts の一文（2 章）
- ドリル・ゲームの README：`記録はこの端末の中だけに保存し、この端末の外には送りません`
- 外へ送る機能があるツールは、押したときだけ何を送るかを 1 行足す（例：こっそりネコ「みんなのランキングに登録したときだけ、ニックネームと記録を送ります」）

### 3.7 README の構成

計算ツールの README は次の順に書く。`##` の見出しは下の 6 つだけにし、名前も変えない。ツールごとの説明（入れるもの・出すもの、なぜその計算が要るかなど）は「できること」の中に `###` で書く。

1. 先頭のブロック：`<div align="center">` で囲んで中央にそろえ、上から次の順に置く（GitHub の README では `<div>` の中の Markdown が効かないので、HTML で書く）
   - アイコン：`<img src="icons/icon-512.png" width="112" alt="">`（ドリルは `docs/icons/icon-512.png`）
   - 見出し：`<h1>日本語名（リポジトリ名）</h1>`
   - 説明：`<p>` に、1 文目を `<b>` で太字にして置き、`<br>` で改行して残りの文を続ける。1 文目は「〜する Web ツールです。」で終える。2 つのドリルは「〜学べる学習アプリです。」とする
   - リンクの行：`<p>` に「 · 」でつなぐ。計算ツールは `Web 版を開く`（太字、公開 URL）・`QC Workbench`・`できること`・`計算の検証`。2 つのドリルは `Web 版を開く`（太字）・`Android アプリ（APK）`（最新の Release）・`QC Workbench`・`特長`。ポータルに載せないツールは `QC Workbench` を外す
   - バッジ：shields.io の `style=flat`。計算ツールはテスト（`test.yml` の結果）・`PWA | offline`・ライセンスの 3 つで、色は `--accent` のライト `#1d5c96`。2 つのドリルは最新版・テスト・`Android`・ライセンスの 4 つで、色は各ドリルのアクセント色
   - スクリーンショット：1 枚目（ドリルは 4 枚を横に並べる）。日本語の字体で撮る
2. 公開 URL はリンクの行の `Web 版を開く` に置き、本文には書かない
3. 箇条書き（この順）：
   - `インストールは不要で、ブラウザで開くだけで使えます`
   - データの扱い（3.6）
   - Google Fonts の一文（2 章）
   - 入力を端末に保存するツールは `入力した値はこの端末のブラウザに自動で保存し、次に開いたときに続きから使えます`
   - `一度開けば**オフラインでも動きます**。スマートフォンやPCにアプリとして追加することもできます`
4. 2 枚目からのスクリーンショット（あれば）
5. `## できること`：入力の流れと、出力の一覧
6. `## 計算の定義`：式と出典の規格・資料。「解説」タブに式と出典があるツールは、そこへの案内の 1 文でよい
7. `## 使うときの注意`：適用範囲の外を具体的に
8. `## 計算の検証`：照合した公表値の出典・件数・最大の差。公表値がない項目はその旨と確かめ方
9. `## 開発者向け`：`ファイル構成・テスト・公開の手順は [docs/development.md](docs/development.md) にあります。` の 1 文
10. `## ライセンス`

端末内処理・オフラインなど処理のしかたの説明は README に書き、画面のフッターには書かない。支援リンクは README に書かない（4 章）。2 つのドリルは学習アプリなので、先頭のブロック（1）だけに従い、ほかはこの構成の対象外（「特長」「はじめかた」「使い方」などで書く）。

## 4. フッターと支援リンク（Buy Me a Coffee）

- 各ツールのフッターは `GitHub ・ MIT License ・ ☕ 開発を応援する（Buy Me a Coffee）` の 3 つだけにする。区切りは「 ・ 」
- 処理のしかた（端末内で処理する、オフラインで使える）はフッターに書かない。README に書く（3.7）。計算式・出典などの補足もフッターに置かず、本文の注記か「解説」タブに置く
- 例外は次の 2 つだけ
  - PDF圧縮：GitHub の次に `GNU AGPL v3` と `圧縮エンジン：Ghostscript © Artifex Software, Inc.` を置き、GitHub のリンクは `GitHub（ソースコード）` とする（Ghostscript の AGPL v3 によるライセンスと著作権の表示、ソースの入手先の明示のため）
  - 2 つのドリル：アプリの画面の下に `アプリ名 v版（日付 更新）・非公式の学習教材です` と支援リンクを置く（Android 版と Web 版の版を見分けるためと、非公式であることを示すため）

- 置き場所は各ページのフッターだけ。見出し・カード・入力や結果の近くには置かない。モーダル・浮いて表示するボタンも使わない
- 文言は `☕ 開発を応援する（Buy Me a Coffee）`。☕ には `aria-hidden="true"` を付ける。行き先が分かるようにサービス名を必ず括弧で添える
- 色は本文の文字色を引き継ぐ（フッターの `--ink2`）。`--muted` はフッターには使わない（`--muted` は注記・単位・規格タグ用の色。決めた当時のライトの `--muted` `#74818e` は地 `#eef1f4` で 3.51:1 しかなく、4.5:1 に届かなかった。今の値と比は 1.1）。Buy Me a Coffee の黄色やボタン画像は使わない
- リンク先は `https://buymeacoffee.com/kotaooka`。`target="_blank" rel="noopener"` で開き、入力中の内容を失わないようにする
- Buy Me a Coffee の公式ウィジェット（外部の JS や画像）は読み込まない。「入力したデータやファイルは、この端末の外に送りません」の説明と食い違うため
- 印刷・PDF 出力では `@media print` でフッターごと隠す（2 つのドリルも同じ）
- GitHub の Sponsor ボタンは、各リポジトリの `.github/FUNDING.yml`（`buy_me_a_coffee: kotaooka`）で出す。新しいリポジトリを作ったら同じファイルを置く。各 README には支援リンクを書かない
- こっそりネコ（ゲーム）はこの規則の対象外。プレイ中は出さず、結果の画面に「☕ コーヒーをおごる」を置く

## 5. 画面の配置

- 左上は `QC Workbench › ツール名`（3.1。例外も 3.1 に書く）
- 本文（ヘッダーの中身・本文・フッター）の最大幅は 1120 px にする。例外：公差積み上げ計算は横 1200 px 以上で入力と結果の 2 列にし、1800 px まで広げる。2 つのドリルは学習画面なので 760 px
- スマホ幅（760 px 以下）でも、主な結果がスクロールせずに見えるようにする
- ヘッダーは PC では上に固定（`position: sticky`）してよいが、幅 600 px 未満では固定しない（`@media (max-width: 599px) { … position: static; }`）。スマホでは英語の名前や規格の表記で何行にもなり、画面の大きな部分をふさぐため
- 単位の表示を切り替えられるようにするときは、SI を基本にし、切り替えても計算結果が変わらないようにする
- 表示切替（自動・ライト・ダーク）を置く（1.5）。描画の前に当て、ちらつかせない
- ポータルのカードの図は 132×88 の SVG。色は `currentColor` と `var(--fig-weak)` だけを使う

## 6. 英語版

ポータルと計算ツールには英語版を置く。2 つのドリルとポータルに載せないアプリは日本語だけ。この章に書いていないこと（色・字体・配置・フッターの項目）は、日本語版と同じ規則に従う。

### 6.1 URL と言語の切り替え

- 英語版は日本語版の URL の下の `en/`（例：`https://kotaooka.github.io/cpk-calc/en/`）。ポータルは `https://kotaooka.github.io/qc-workbench/en/`
- ブラウザの言語で自動に切り替えない。ヘッダーの表示切替のボタンの前に、もう一方の言語へのリンクを置く。日本語版では `English`、英語版では `日本語`。リンクには `hreflang` と `lang`（`en` または `ja`）を付ける
- 英語版の左上は `QC Workbench › 英語名`（6.2）。`QC Workbench` は英語版のポータル（`/qc-workbench/en/`）へのリンクにする
- 入力の保存と表示切替の保存キーは日本語版と共通にする（どちらの言語で開いても続きから使える）

### 6.2 名前

画面の左上（h1）とポータルのカードの英語名は次のとおり。リポジトリ名は変えない。

| 日本語名 | 英語名 |
|---|---|
| 測定システム解析 | Measurement System Analysis |
| 工程能力解析 | Process Capability Analysis |
| 抜取検査計算機 | Acceptance Sampling Calculator |
| ロジスティック回帰 | Logistic Regression |
| 実験計画法 | Design of Experiments |
| 公差積み上げ計算 | Tolerance Stack-up Calculator |
| はめあい・ねじ公差計算機 | Fit and Thread Tolerance Calculator |
| 熱膨張計算機 | Thermal Expansion Calculator |
| 締付けトルク計算機 | Bolt Tightening Torque Calculator |
| 普通公差計算機 | General Tolerance Calculator |
| 三角形計算機 | Triangle Calculator |
| トグルクランプ締圧力計算機 | Toggle Clamp Force Calculator |
| 両面テープの反り許容計算 | Double-Sided Tape Warp Calculator |
| 色差計算機 | Color Difference (ΔE) Calculator |
| データム自由度ビューア | Datum Degrees of Freedom Viewer |

- 英語名は各語の頭を大文字にする（Title Case。前置詞・冠詞・接続詞は小文字）
- ポータルのグループ名：`Data Analysis (Statistics)`・`Engineering Calculations (Dimensions, Mechanisms, Color)`・`Learn Visually`。英語版のポータルにはドリルのグループを出さない

### 6.3 ページのタイトル（`<title>` と `og:title`）

- 形は `検索される一般名 + Calculator（または Tool） | 主な機能 3〜4 個`。区切りは ` | `（前後に半角空白）、機能は `, ` でつなぐ（例：`Process Capability (Cp, Cpk) Calculator | Ppk, Control Charts, Histogram`）
- 先頭には英語で検索される言葉を置く。略語は括弧で添える
- 60 字程度まで。それより後ろは検索結果で切れることがあるので、大事な言葉を前に置く
- `<title>` と `og:title` は同じ文字列にする

### 6.4 画面の文言

- アメリカ英語で書く（color・analyze）
- 見出し・ボタン・ラベルは文頭だけを大文字にする（Sentence case。例：`Enter example`）。h1 とポータルの英語名だけは 6.2 の Title Case
- ボタンは何が起きるかを動詞の命令形で書く（例：`Analyze`、`Compare`、`Enter example`）。入力をまとめて消すボタンは `Clear inputs`、一部だけ消すときは対象を書く（例：`Clear data`）
- 説明・注意は平叙文で、何が起きていて、どう見ればよいかまで書く（3.4 と同じ考え方）。感嘆符は使わない。`please` は付けない
- ポータルのカードの説明は動詞の三人称単数で始め、できることを `, ` でつなぐ。最後のピリオドは付けない（例：`Converts a measured length to its size at 20 °C, computes ...`）
- 数値と単位の間に半角空白を入れる（`150 mm`、`20 °C`、`5 %`、`95 % confidence`）。ISO 80000-1 と SI の書き方に合わせる。ただし `±` と `×10⁻⁶/K`、角度の `°`・`′`・`″`（`2.18°`、`30° 15′`）は数値に付けて書く。グラフの軸の目盛りは幅が限られるので `%` を詰めてよい。小数点は `.`、桁区切りは入れない
- 用語は 6.6 の用語表に合わせる。表に無い語は ISO・ASTM などの英語の規格での言い方に合わせ、決めたら用語表に足す

### 6.5 規格の表記

- 対応する国際規格がある JIS は、`JIS B 0401-1 (ISO 286-1)` のように括弧で並べる。並べるのは次をすべて満たすものだけ
  - 対応の度合いが一致（IDT）か修正（MOD）
  - 対応先が正式の ISO（原案の ISO/DIS ではない）で、廃止されていない
  - 修正（MOD）なら、JIS が今の版の ISO に合わせて改正されている（古い版の ISO との MOD は、今の ISO と内容が違うことがあるため並べない）
  - 対応先が 1 つ（いくつもの ISO をまとめた JIS は並べない）
- 一致（IDT）でも、対応する ISO に新しい版が出ている（または出ているか確かめられていない）ときは、`JIS B 1054-1 (ISO 3506-1:2009)` のように ISO に年を付け、どの版と同じかを示す
- 上の条件に合わないもの・同等でない（NEQ）もの・対応する国際規格が無い JIS は、JIS の番号だけを書く。必要なら日本の規格であることを `Japanese Industrial Standard` と添える
- 計算に使う表は日本語版と同じ JIS の表のまま。国際規格と値が違うところがあるツールは、その旨を「使うときの注意」に書く
- 部に分かれた JIS を部番号なしで引くとき（日本語版が部番号なしで書いているとき）は、各部が上の条件を満たす場合だけ `JIS B 0401 (ISO 286)` のように ISO も部番号なしで並べる
- 対応の表は 6.8

### 6.6 用語表

| 日本語 | 英語 |
|---|---|
| 規格（上限・下限） | specification limit (USL, LSL) |
| 工程能力指数 | process capability index |
| 管理図 | control chart |
| 抜取検査 / なみ検査 / きつい検査 / ゆるい検査 | acceptance sampling / normal inspection / tightened inspection / reduced inspection |
| 合格判定個数 | acceptance number |
| 合否の判定（合格 / 条件付き / 不合格） | Pass / Marginal / Fail（規格・公差に入るかの判定。2 段の判定は内容に合わせた言葉でよい） |
| MSA の評価（合格 / 条件付き / 不合格） | Acceptable / Marginal / Unacceptable（AIAG の MSA マニュアルの言い方。製品の合否と読まれないように） |
| 直交表 / 擬水準法 / SN比 | orthogonal array / dummy-level method / S/N ratio |
| はめあい / すきま / しめしろ | fit / clearance / interference |
| 公差 / 普通公差 | tolerance / general tolerances |
| 締付けトルク / 軸力 | tightening torque / clamp force |
| 線膨張係数 | coefficient of linear thermal expansion (CTE) |
| 測定値 / 換算 | measured value / conversion |
| 係数のばらつき / 温度の誤差 / ずれの幅 | coefficient uncertainty / temperature error / error range |
| 最大 / 二乗和 | worst case / RSS |
| データム / 自由度 | datum / degrees of freedom |
| 位置度 / 面の輪郭度 | position / profile of a surface |
| 色差 | color difference |
| 反り | warp |
| 公差域クラス / 公差等級（IT） | tolerance class / tolerance grade（ISO 286。普通公差の精級〜極粗級は ISO 2768 に合わせて tolerance class） |
| 基準寸法 / 上・下の許容差 | nominal size / upper / lower limit deviation |
| 有効径 / 応力断面積 | pitch diameter / stress area |
| 強度区分 / 降伏点 | property class / yield strength |
| 許容締付け軸力（VDI 2230 の FMzul） | permissible assembly preload（ほかの「軸力」は clamp force） |
| 締圧力（クランプ） | clamping force（ボルトの軸力 clamp force と分ける） |
| 不良率 / 不良品 | fraction (percent) nonconforming / nonconforming item |
| 規格外れ（率） | out of spec |
| 異常判定ルール | tests for special causes |
| 試料 | sample |
| 寄与率 | contribution ratio（分散分析）/ contribution（公差の積み上げの寄与） |
| 許容差の配分 | tolerance allocation |
| 定盤 | surface plate |
| 公差記入枠 / 公差域 / 理論的に正確な寸法 | feature control frame / tolerance zone / theoretically exact dimension |
| データム形体 / 第1・第2・第3データム | datum feature / primary / secondary / tertiary datum |
| 直角度 / 振れ | perpendicularity / run-out（規格の語は ISO の綴りのまま） |
| 「解説」タブ / 「計算」タブ | Guide / Calculation |
| 結果をコピー（Excel用） | Copy results (for Excel) |
| 判定なし | N/A |

### 6.7 フッター・README・データの扱い

- フッター：`GitHub · MIT License · ☕ Support development (Buy Me a Coffee)`。区切りは「 · 」。ほかは 4 章と同じ
- 表示切替のボタン：`Theme: Auto`・`Theme: Light`・`Theme: Dark`
- データの扱い（3.6）：画面とポータルは `Your data and files never leave this device`（ポータルは最後のピリオドを付けない）
- README の英語版は `README.en.md`。構成は 3.7 と同じで、`##` の見出しは `Features`・`Calculation definitions`・`Notes on use`・`Verification`・`For developers`・`License` の 6 つ。リンクの行は `Open the web app`（太字）・`QC Workbench`・`Features`・`Verification`。スクリーンショットは英語版の画面を使う
- `README.md` のリンクの行の最後に `English`（`README.en.md` へ）を、`README.en.md` には `日本語`（`README.md` へ）を足す
- README.en.md の箇条書き：`No installation needed: open it in your browser.`・`**Your data and files never leave this device.** All calculations run in your browser.`・`The fonts (BIZ UDPGothic, IBM Plex Mono) are loaded from Google Fonts, so opening the page connects to Google's servers.`・（入力を保存するツール）`Your inputs are saved in this browser and restored the next time you open it.`・`Once opened, it **works offline**. You can also add it to your phone or PC as an app.`

### 6.8 JIS と国際規格の対応

ツールが使っている JIS と、英語版での書き方。2026-12-08 に日本規格協会（JSA）の Webdesk の規格のページ（「対応国際規格」「同等性」「状態」の欄）で確かめた。JIS か ISO が改正されたら、この表と各ツールの表記を直す。

| JIS（年） | 対応する ISO（年） | 度合い | 英語版での書き方 | 主に使うツール |
|---|---|---|---|---|
| Z 9020-2:2025 | ISO 7870-2:2023 | MOD | `JIS Z 9020-2 (ISO 7870-2)` | cpk-calc・msa-calc |
| Z 9015-1:2006 | ISO 2859-1:1999 | IDT | `JIS Z 9015-1 (ISO 2859-1)` | sampling-calc |
| B 0401-1:2016 / -2:2016 | ISO 286-1:2010 / -2:2010 | IDT | `JIS B 0401-1 (ISO 286-1)`・`JIS B 0401-2 (ISO 286-2)` | fit-calc |
| B 0205-1〜4:2001 | ISO 68-1:1998・ISO 261:1998・ISO 262:1998・ISO 724:1993 | IDT | `JIS B 0205-1 (ISO 68-1)` など | fit-calc |
| B 0209-1:2001 | ISO 965-1:1998 | IDT | `JIS B 0209-1 (ISO 965-1:1998)` | fit-calc |
| B 0209-4:2001 | ISO 965-4:1998 | IDT | `JIS B 0209-4 (ISO 965-4:1998)`。第 4 部は溶融亜鉛めっきのおねじの部なので、使っている表が本当に第 4 部かを確かめてから書く | fit-calc |
| B 0680:2023 | ISO 1:2022 | MOD | `JIS B 0680 (ISO 1)` | thermal-expansion-calc |
| B 1084:2007 | ISO 16047:2005 | IDT | `JIS B 1084 (ISO 16047)` | torque-calc |
| B 1044:2024 | ISO 4042:2022 | IDT | `JIS B 1044 (ISO 4042)` | fit-calc |
| B 1051:2014 | ISO 898-1:2013 | IDT | `JIS B 1051 (ISO 898-1)` | torque-calc |
| B 1054-1:2013 | ISO 3506-1:2009 | IDT | `JIS B 1054-1 (ISO 3506-1:2009)` | torque-calc |
| B 0405:1991 | ISO 2768-1:1989 | IDT | `JIS B 0405 (ISO 2768-1)` | gentol-calc |
| B 0419:1991 | ISO 2768-2:1989 | IDT | `JIS B 0419 (ISO 2768-2)` | gentol-calc |
| B 4652:2008 | ISO 6789:2003 | MOD | `JIS B 4652`（ISO 6789 は 2017 年に 2 部に分かれたため並べない） | torque-calc |
| B 1083:2008 | なし | — | `JIS B 1083` | torque-calc |
| B 1001:1985 | ISO 273:1979 | MOD | `JIS B 1001`（古い版との MOD） | torque-calc |
| B 1180:2014 | ISO 4014 など 7 件 | MOD | `JIS B 1180`（いくつもの ISO をまとめた JIS） | torque-calc |
| B 0403:1995 | ISO 8062:1994 | MOD | `JIS B 0403`（ISO 8062:1994 は廃止） | gentol-calc |
| B 0408:1991・B 0410:1991 | なし | — | `JIS B 0408`・`JIS B 0410` | gentol-calc |
| B 0022:1984 | ISO 5459:1981 | MOD | `JIS B 0022`（古い版との MOD） | datum-dof |
| B 0021:1998 | ISO/DIS 1101:1996 | IDT | `JIS B 0021`（対応先が原案） | datum-dof |

- **JIS B 4650（手動式トルクレンチ）は 2008-04-20 に廃止**され、JIS B 4652 に移った。B 4650 を引いているツールは、日本語版も B 4652 に直す
- JIS Z 9020-2 は 2025 年に改正された。2023 年版を引いているツールは、2025 年版で係数や表が変わっていないかを確かめる
- 「主に使うツール」は目安。各ツールの英語版を作るときに、README・画面に書いてある JIS をこの表と突き合わせる

### 6.9 検索エンジン向けの記述

日本語版・英語版の両方の `<head>` に置く。

- `canonical` は自分自身の URL
- `<link rel="alternate" hreflang="ja">`（日本語版）・`hreflang="en"`（英語版）・`hreflang="x-default"`（日本語版）の 3 本
- `og:locale` は日本語版 `ja_JP`、英語版 `en_US`。もう一方を `og:locale:alternate` に書く
- 構造化データ（JSON-LD）：計算ツールは `WebApplication`（`name`・`description`・`url`・`inLanguage`・`applicationCategory: "BusinessApplication"`・`operatingSystem: "Any"`・`isAccessibleForFree: true`・`offers`（価格 0））。ポータルは `WebSite`
- `og:image` は英語版では英語の画面の og 画像（`og-en.png`）
