# push の前の確認

QC Workbench のツール（計算ツール・2 つのドリル）で、push の前に必ず行う。CI と同じ検査に加え、公開ファイルの更新漏れ・README の記載・規格との照合をまとめて確かめる。

## 手順

0. いまの変更を確かめる：先に `git fetch origin` で main を最新にしてから、`git status --short` と `git diff origin/main --stat`（fetch しないと、古い main と比べることになる）。未コミットの変更があれば先にコミットする（CI の `git diff --exit-code` はコミット済みの状態でしか正しく判定できない）。push はまだしない。
1. そのリポジトリの `CLAUDE.md` の「push する前に」にあるコマンドを、上から順にすべて実行する。1 つでも失敗したら止めて原因を調べる。期待値・許容差を緩めて通すことはしない。Python は 3.11 以上で動かす（markdown の最新版（CI が入れるもの）が 3.10 以下では入らない）。
2. 公開ファイルの更新漏れを確かめる。リポジトリの形で見る場所が違う。

   | 形 | 公開ファイル | 確かめること |
   |---|---|---|
   | `version.js` を持つ計算ツール（datum-dof と、これから作るツール） | `index.html`・`js/`・`icons/` など利用者に届くもの | `git diff origin/main -- version.js` で版が上がっている。新しく公開に加えたファイルが `sw.js` の `ASSETS` にある |
   | ルートを公開する計算ツール（上以外） | `index.html`・`js/`・`icons/`・`docs/explanation.md` など利用者に届くもの | `git diff origin/main -- sw.js` で `VERSION` が上がっている。新しく公開に加えたファイルが `ASSETS` にある |
   | `docs/` を公開する計算ツール（stackup-calc） | `src/` と、`docs/` の中の利用者に届くもの | `git diff origin/main -- docs/sw.js` で `VERSION` が上がっている。新しいファイルが `ASSETS` にある |
   | 2 つのドリル | 保存するファイル（アイコンなど） | 増やした・差し替えたときは `docs/sw.js` の `CORE` に入っていて、`CACHE` の末尾の番号が上がっている。`docs/index.html` だけの変更なら書き換え不要（ページ本体は通信優先で取る） |

3. README の記載を確かめる。
   - 計算ツール：計算・表・テストを変えたときは、テストの出力（照合件数・最大の差）と README の「計算の検証」の記載が一致しているか。違えば README を直す
   - ドリル：問題・解答・解説を変えたときは、README に載せている問題数などの記載が実際と合っているか
4. 画像の撮り直しを、差分で確かめる（`references/images.md`）。`git diff origin/main --name-only` を見て、次のどちらかなら ✕ にする。
   - 画面に出るもの（`index.html`・CSS・`js/` の画面の処理・`i18n/en.json`・`en/`、`docs/` を公開するツールは `src/`）が変わったのに、`docs/screenshots/` が変わっていない。ただし、変えたところが撮る画面に写らないときは ○ にして、写らない理由を根拠に書く
   - `make_og.py`、ツール名、説明、規格の札が変わったのに、`og.png`・`og-en.png` が変わっていない
   あわせて、`tools/qcw_shot.py` と `tools/qcw_og.py` がこのスキルの `assets/` のものと同じかを確かめる：`git diff --no-index --exit-code --ignore-cr-at-eol <このスキルのフォルダ>/assets/qcw_shot.py tools/qcw_shot.py`（`qcw_og.py` も同じ。`docs/` を公開するツールでも置き場所は `tools/`）。違えば `assets/` のものを写す。まだ共通部分を分けていないツールは、`screenshots.py`・`make_og.py` を `references/images.md` の形に書き換える。
5. 英語版を確かめる（計算ツールとポータル。ドリルは該当なし）。画面の文を変えたときは、`i18n/en.json` に訳を足して `node tools/make-en.js` で作り直したか、`node tests/test.js` の英語版のテストと `node tools/check-en.js` が通るか、`README.en.md` が `README.md` と同じ内容か（`references/english.md`）。
6. 計算・規格の表・判定の境界・期待値を変えたときは、小さな変更・不具合修正でも、規格の照合を別のエージェントに任せる。Agent ツール（general-purpose）に `references/standard-checker.md` の本文と対象のリポジトリのパスを渡し、報告の指摘を 1 つずつ確かめて片付ける。「要修正」は直してから照合し直す。「要確認」（規格の原文が手元に無いなど）は、自分で一致とみなさない。app-dev-workflow の「要確認」ラベルの Issue にチェックリストとして残し、報告の「残っている問題」にリンクを書く。「要確認」だけが残ったときは、表を ○ にして、根拠に Issue のリンクを書く。
7. 結果を次の表で報告する。✕ が 1 つでもあれば push しない。

| 項目 | 結果（○／✕／該当なし） | 根拠（実行したコマンドと出力の要点） |
|---|---|---|
| CI と同じ検査 | | |
| sw.js の版・保存するファイル | | |
| README の記載 | | |
| 画像の撮り直し・共通部分 | | |
| 英語版 | | |
| 規格の照合 | | |
