<div align="center">

<h1>QC Workbench</h1>

<p><b>品質管理の計算ツールと問題集の入口ページ。</b></p>

<p>
<a href="https://kotaooka.github.io/qc-workbench/"><b>サイトを開く</b></a> ·
<a href="DESIGN.md"><b>見た目の規則（DESIGN.md）</b></a> ·
<a href="#ツールを追加するとき"><b>ツールを追加するとき</b></a> ·
<a href="README.en.md" lang="en"><b>English</b></a>
</p>

<p>
<img src="https://img.shields.io/badge/tools-12%20+%202%20drills-1d5c96?style=flat" alt="tools 12 + 2 drills">
<img src="https://img.shields.io/badge/GitHub%20Pages-live-1d5c96?style=flat" alt="GitHub Pages live">
<a href="LICENSE"><img src="https://img.shields.io/github/license/kotaooka/qc-workbench?style=flat&color=1d5c96" alt="License"></a>
</p>

<p>
<img src="og.png" width="720" alt="QC Workbench">
</p>

</div>

<!-- このツール表は tools/make_readme.py が index.html から作る。手で直さない -->
<!-- tools:start -->
| 区分 | ツール | 公開ページ | リポジトリ |
|---|---|---|---|
| データ解析（統計） | 工程能力解析 | https://kotaooka.github.io/cpk-calc/ | [cpk-calc](https://github.com/kotaooka/cpk-calc) |
| データ解析（統計） | 実験計画法 | https://kotaooka.github.io/doe-calc/ | [doe-calc](https://github.com/kotaooka/doe-calc) |
| データ解析（統計） | ロジスティック回帰 | https://kotaooka.github.io/logit-calc/ | [logit-calc](https://github.com/kotaooka/logit-calc) |
| 測定・検査 | 測定システム解析 | https://kotaooka.github.io/msa-calc/ | [msa-calc](https://github.com/kotaooka/msa-calc) |
| 測定・検査 | 抜取検査計算機 | https://kotaooka.github.io/sampling-calc/ | [sampling-calc](https://github.com/kotaooka/sampling-calc) |
| 測定・検査 | 色差計算機 | https://kotaooka.github.io/deltae-calc/ | [deltae-calc](https://github.com/kotaooka/deltae-calc) |
| 公差・寸法 | 普通公差計算機 | https://kotaooka.github.io/gentol-calc/ | [gentol-calc](https://github.com/kotaooka/gentol-calc) |
| 公差・寸法 | はめあい・ねじ公差計算機 | https://kotaooka.github.io/fit-calc/ | [fit-calc](https://github.com/kotaooka/fit-calc) |
| 公差・寸法 | 公差積み上げ計算 | https://kotaooka.github.io/stackup-calc/ | [stackup-calc](https://github.com/kotaooka/stackup-calc) |
| 公差・寸法 | 熱膨張計算機 | https://kotaooka.github.io/thermal-expansion-calc/ | [thermal-expansion-calc](https://github.com/kotaooka/thermal-expansion-calc) |
| 公差・寸法 | 三角形計算機 | https://kotaooka.github.io/triangle-calc/ | [triangle-calc](https://github.com/kotaooka/triangle-calc) |
| 公差・寸法 | データム自由度ビューア | https://kotaooka.github.io/datum-dof/ | [datum-dof](https://github.com/kotaooka/datum-dof) |
| 締結・固定 | 締付けトルク計算機 | https://kotaooka.github.io/torque-calc/ | [torque-calc](https://github.com/kotaooka/torque-calc) |
| 締結・固定 | トグルクランプ締圧力計算機 | https://kotaooka.github.io/clamp-calc/ | [clamp-calc](https://github.com/kotaooka/clamp-calc) |
| 締結・固定 | 両面テープの反り許容計算 | https://kotaooka.github.io/tape-warp-calc/ | [tape-warp-calc](https://github.com/kotaooka/tape-warp-calc) |
| 締結・固定 | 片持ち梁たわみ計算機 | https://kotaooka.github.io/cantilever-calc/ | [cantilever-calc](https://github.com/kotaooka/cantilever-calc) |
| 問題集 | QC2級ドリル | https://kotaooka.github.io/qc2-drill/ | [qc2-drill](https://github.com/kotaooka/qc2-drill) |
| 問題集 | 幾何公差ドリル | https://kotaooka.github.io/gdt-drill/ | [gdt-drill](https://github.com/kotaooka/gdt-drill) |
<!-- tools:end -->

## ファイル

```
index.html                     入口ページ（ツール一覧は中の tools 配列）
en/index.html                  英語版の入口ページ。tools/make-en.js が index.html と i18n/en.json から作る（手で直さない）
i18n/en.json                   英語の訳（日本語の文 → 英語の文の辞書。規格の札など日本語でない文も、ここにあれば置き換える）
tools/make-en.js               en/index.html を作る。--check で食い違いを確かめる（CI でも実行）
README.en.md                   英語の README（ツール表は en/index.html から作る）
og-en.png                      英語版の SNS 共有用の画像。tools/make_og.py --en で作る
og.png                         SNS 共有用の画像（1200×630）。tools/make_og.py で作り直せる
tools/make_og.py               og.png を作り直すスクリプト（ツール名の一覧はスクリプト内の TOOLS）
tools/make_readme.py           README.md と README.en.md のツール表を index.html・en/index.html の tools 配列から作り直すスクリプト
.github/workflows/readme.yml   push 時に make_readme.py を実行し、表が変わればコミットする
googlede6a9549483e5636.html    Search Console の所有権確認ファイル（消さない）
LICENSE                        MIT ライセンス
.claude-plugin/marketplace.json  プラグインのマーケットプレイス（qc-workbench-new-tool スキルを配る）
skill/qc-workbench-new-tool/   ツールを作る・直すときの Claude Code 向けスキル
```

## ツールを追加するとき

新しいツールを公開したら、次の5か所を更新する。README のツール表は `index.html` から自動で作られるので、手で直さない。

1. **このリポジトリの `index.html`**：`tools` 配列に1項目を足す（`section`・`fig`・`name`・`desc`・`std`・`open`・`repo`、Android 版があれば `android`）。`fig` は行の左に描く図の名前で、`figs` に同じ名前の関数（viewBox 132×88 の SVG を返す。色は `currentColor`）を足す。グループを増やすときは `groups` にも足す。
2. **ルートのリポジトリ（[kotaooka/kotaooka.github.io](https://github.com/kotaooka/kotaooka.github.io)）の `pages.json`**：ページを1件足し、`lastmod` を公開日にして、`python tools/make_sitemap.py` で `sitemap.xml` を作り直す。サイトマップはルートの1か所にまとめている（Google は、ルートで所有者確認したサイトマップからでないと、別のフォルダのツールの URL を受け付けないため）。
3. **ツール側の OGP**：`<head>` に description、canonical、`og:*`（`og:site_name` は `QC Workbench`）、`twitter:card` を入れ、1200×630 の `og.png` をツールの公開フォルダに置く。`og:image` は絶対 URL で書く。
4. **ツール側の戻るリンク**：画面上部の見出しの前に `https://kotaooka.github.io/qc-workbench/` へのリンク（表示は「QC Workbench ›」）を置く。
5. **英語版**：`i18n/en.json` に、足した `name`・`desc`・`std` の訳を足して `node tools/make-en.js` を実行する（訳が無い文があると止まる）。ツールに英語版があれば `tools` の項目に `en: true` を書く（英語版のポータルからそのツールの `/en/` へリンクし、無ければ「Japanese only」と出す）。英語名と規格の書き方は `DESIGN.md` の 6 章

ツール側のリポジトリには `LICENSE` を置く（MIT。GPL 系のライブラリを組み込むときはそのライセンスに合わせる。例：AGPL のライブラリを使うなら AGPL-3.0）。

README のツール表は、`main` に push すると GitHub Actions（`.github/workflows/readme.yml`）が `python tools/make_readme.py` を実行し、変わっていればコミットする。手元で先に作り直してもよい（`python tools/make_readme.py`、確認だけなら `--check`）。表の並びは `groups` の順、区分の中は `tools` 配列の順。

ツールの中身を大きく更新したときは、ルートのリポジトリの `pages.json` の該当ページの `lastmod` も更新する。

## og.png の作り直し

`python tools/make_og.py [フォントのフォルダ]` で作り直す。ツールを追加したらスクリプト内の `TOOLS` と `SUBTITLE` も直す。英語版の og-en.png は `--en` を付ける。

文字は画像に焼き込んでいるので、表示する側のフォントに左右されない。字体はサイトと同じ BIZ UDPゴシックを使う。Windows に付いている `BIZ-UDGothicR.ttc`・`BIZ-UDGothicB.ttc` か、Google Fonts の `BIZUDPGothic-Regular.ttf`・`-Bold.ttf` を読む（フォルダを省略すると `C:\Windows\Fonts` と `~/.fonts` を探す）。

SNS は一度読んだ画像をしばらく保持するので、差し替え直後に共有すると古い画像が出ることがある。

## ツールを作るためのスキル

QC Workbench のツールを作る・直すときの Claude Code 向けスキル（`qc-workbench-new-tool`）を、このリポジトリから配っている。中身は `skill/qc-workbench-new-tool/` にある。Claude Code 2.1.275 以降なら、次の 1 行で入る。

```
/plugin install qc-workbench-new-tool --marketplace kotaooka/qc-workbench
```

claude.ai は、`main` にマージされた版を自動で取り込む。

## ライセンス

[MIT](LICENSE)
