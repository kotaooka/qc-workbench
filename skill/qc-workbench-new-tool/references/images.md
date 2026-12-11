# スクリーンショットと og 画像

計算ツールの README のスクリーンショット（`docs/screenshots/`）と SNS 共有用の og 画像は、どのツールも同じ形のスクリプトで作る。手で作らない。

共通部分はファイルに分け、このスキルの `assets/qcw_shot.py`・`assets/qcw_og.py` を各リポジトリの `tools/` にそのまま写す（ツールを単体で配布できるようにするため。DESIGN.md の冒頭と同じ考え）。コードの中に「ここから共通」のような注釈は書かない（app-dev-workflow と同じく、コードにコメントを書かない）。共通部分を直すときは、`assets/` を先に直してから全ツールに写す。

## 用意するもの

- Python 3.11 以上（`tools/build.py` が使う markdown の最新版（CI が入れるもの）が 3.10 以下では入らない）
- `pip install playwright pillow` と `python -m playwright install chromium`
- 画面の字体：`npm pack @fontsource/biz-udpgothic@5.3.0 @fontsource/ibm-plex-mono@5.3.1` を展開し、`fontsource-biz-udpgothic-*/package` と `fontsource-ibm-plex-mono-*/package` を 1 つのフォルダ（FONT_DIR）に置く
- 字体の版は上の版に固定する（版が変わると、画面を変えていなくても画像が少しずつ変わるため）。版を上げるときは、このファイルを直してから全ツールの画像を撮り直す
- og 画像の字体：BIZ UDPゴシックの TTF（`BIZUDPGothic-Regular.ttf`・`BIZUDPGothic-Bold.ttf`。Google Fonts の `ofl/bizudpgothic`）を 1 つのフォルダに置く。Windows に入っていればフォルダの指定は要らない

## `tools/screenshots.py`

```
python tools/screenshots.py FONT_DIR
```

- スクリプトが自分で一時的な HTTP サーバーを立てて公開フォルダを開く（別のウィンドウで `http.server` を起動しなくてよい）。`file://` では開かない（Service Worker・fetch の挙動が公開時と変わるため）
- Google Fonts への要求を FONT_DIR の字体で返し、画面と同じ字体で撮る
- PC 幅（ライト）と、スマホ幅 390×844・2 倍（ダーク）を撮る。どの画面を撮るかはツールごとに決める
- og 画像はこのスクリプトでは作らない（下の `tools/make_og.py`）
- app-dev-workflow の `check-web.mjs` も画面を撮るが、それは検査とリリース前の確認に使い、README には使わない。README の画像は `screenshots.py` で撮る
- 英語版（`en/index.html`）も同じ画面を撮り、`en-` を頭に付けて保存する（`en-main.png` など。README.en.md が使う）。字体の確かめ方は下の「字体の確かめ方」

共通部分は `tools/qcw_shot.py` に置き、`screenshots.py` には撮る画面のことだけを書く。`qcw_shot.py` はこのスキルの `assets/qcw_shot.py` をそのまま写し、リポジトリで書き換えない。`docs/` を公開するツール（stackup-calc）は `serve(ROOT / 'docs')` にする。

`qcw_shot.py` にあるもの：

| 名前 | 中身 |
|---|---|
| `ROOT`・`OUT`・`FONT_DIR` | リポジトリのルート、`docs/screenshots/`、引数で渡した字体のフォルダ（無ければ `fonts`） |
| `serve(site=ROOT)` | 一時的な HTTP サーバーを立て、`http://127.0.0.1:<番号>/` を返す |
| `route_fonts(page)` | Google Fonts への要求を FONT_DIR の字体で返す。字体のフォルダが無ければ、その旨を出して止まる |
| `open_page(browser, url, ui_text, num_text='1.33', **ctx)` | `service_workers='block'` の context でページを開き、`route_fonts` と下の「字体の確かめ方」を済ませてから返す。`ctx` は `new_context` に渡す（既定の幅は 1280×900） |

`screenshots.py` の形：

```python
from playwright.sync_api import sync_playwright
from qcw_shot import OUT, open_page, serve

URL = serve()

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = open_page(b, URL + 'index.html', '工程能力')
    pg.screenshot(path=str(OUT / 'main.png'))
    en = open_page(b, URL + 'en/index.html', 'Capability', viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True, color_scheme='dark')
    en.screenshot(path=str(OUT / 'en-mobile.png'))
    b.close()
```

見本は cpk-calc の `tools/screenshots.py`（共通部分を `qcw_shot.py` に分ける前のものは、撮る画面の部分だけを参考にする）。

### 字体の確かめ方

`open_page` が、`document.fonts.load` で読み込んでから `document.fonts.check` で確かめる。`check` だけにしない（理由は下の最後の項目）。

- `ui_text` は画面にある見出しなどの文字。日本語ページでは日本語、英語ページでは英語にする（例：`'工程能力'` と `'Capability'`）
- `num_text` は等幅で出す数字（既定は `'1.33'`）。最初の画面に数字が無くても、先に読み込むので確かめられる
- 太字など、ほかの太さも確かめるときは、`open_page` の後に同じように `load` してから `check` する
- `check` は、文字を範囲に含む字体の分割がすべて読み込まれていないと false を返す。BIZ UDPゴシックは分割されていて、半角スペースは英字の分割と和文の分割の 2 つに入っている。英語ページは和文の分割を読まないので、`load` をせずにスペースを含む文字で確かめると、字体が読めていても止まる

## `tools/make_og.py`

```
python tools/make_og.py [TTF のフォルダ]
```

- 1200×630。地は `#1d5c96` から下に向けて少し暗く（DESIGN.md の「色以外で合わせるところ」の節）。ポータル（qc-workbench の `tools/make_og.py`）と同じ組み方にする
- 左：`QC Workbench`、ツール名（太字。長ければ 2 行）、説明 2 行、規格・手法の札 1〜2 段。札の区切りは DESIGN.md の「説明文」の節（「 / 」）
- 右：ツールの中身が分かる図を、白と半透明の白の線と面だけで描く（画面のスクリーンショットは貼らない）
- 字体は BIZ UDPゴシック。数字だけの小さなラベルも同じ字体にする
- 出力はリポジトリのルートの `og.png`（`docs/` を公開するツールは `docs/og.png`）

共通部分は `tools/qcw_og.py` に置き、`make_og.py` にはツールごとに変えるところだけを書く。`qcw_og.py` はこのスキルの `assets/qcw_og.py` をそのまま写し、リポジトリで書き換えない。

`make_og.py` には `NAME`・`SUBTITLE`・`CHIPS`・`FIG_W` と `figure(d, font)` を書き、最後に `render(OUT, NAME, SUBTITLE, CHIPS, figure)` を呼ぶ。`OUT` は `og.png`（`docs/` を公開するツールは `docs/og.png`）。英語版の `og-en.png` は `--en` を付けて作る。`EN` が真のときは、`OUT = 'og-en.png'` と英語の `NAME`・`SUBTITLE`・`CHIPS` にし、図の中の文字も英語にする。英語は長くなるので、名前を 2〜3 行に分けて左の文字と右の図が重ならないようにする。`figure` の中では座標に `K`（2 倍で描いて縮める係数）を掛け、色は `(255, 255, 255, 不透明度)` と `SOFT` だけを使う。

```python
from qcw_og import EN, K, SOFT, render

FIG_W = 380
OUT = 'og.png'
NAME = ['工程能力解析']
SUBTITLE = ['Excel・CSVの測定データから', '工程能力指数と管理図を計算']
CHIPS = [['Cp / Cpk / Pp / Ppk', '管理図'], ['F検定 / t検定 / 相関', '必要データ数']]
if EN:
    OUT = 'og-en.png'
    NAME = ['Process', 'Capability', 'Analysis']
    SUBTITLE = ['Capability indices and control charts', 'from Excel or CSV measurements']
    CHIPS = [['Cp / Cpk / Pp / Ppk', 'Control charts'], ['F-test / t-test / Correlation', 'Sample size']]


def figure(d, font):
    d.line([(0, 360 * K), (FIG_W * K, 360 * K)], fill=(255, 255, 255, 90), width=2 * K)


render(OUT, NAME, SUBTITLE, CHIPS, figure)
```

見本は cpk-calc の `tools/make_og.py`（共通部分を `qcw_og.py` に分ける前のものは、`figure` と文言の部分だけを参考にする）。

## 撮り直すとき

- 見た目（色・字体・配置・文言）を変えたら `screenshots.py` を、ツール名・説明・札を変えたら `make_og.py` を走らせ直す
- 画像を見て、崩れ・字体の抜け・はみ出しが無いか確かめてからコミットする
- 撮る画面の形や並びが変わって画像の縦横が変わったら、ファイル名も変える（app-dev-workflow の決まり。GitHub が README の画像をしばらくキャッシュするため）。README の画像のパスも合わせて直す
