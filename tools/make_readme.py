import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = [
    (ROOT / 'index.html', ROOT / 'README.md', '| 区分 | ツール | 公開ページ | リポジトリ |', set()),
    (ROOT / 'en' / 'index.html', ROOT / 'README.en.md', '| Group | Tool | Web app | Repository |', {'drill'}),
]
START, END = '<!-- tools:start -->', '<!-- tools:end -->'
BADGE = re.compile(r'badge/tools-[^"?]*?-([0-9a-f]{6})\?style=flat" alt="tools [^"]*"')


def objects(text):
    """配列の中身から、いちばん外側の { … } を順に取り出す（文字列の中の括弧は数えない）"""
    out, depth, begin, quote, i = [], 0, None, None, 0
    while i < len(text):
        c = text[i]
        if quote:
            if c == '\\':
                i += 1
            elif c == quote:
                quote = None
        elif c in '"\'`':
            quote = c
        elif c == '{':
            if depth == 0:
                begin = i
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                out.append(text[begin:i + 1])
        i += 1
    return out


def field(obj, key):
    m = re.search(r'\b' + key + r'\s*:\s*"((?:[^"\\]|\\.)*)"', obj)
    return m.group(1) if m else None


def load(index):
    html = index.read_text(encoding='utf-8')
    g = re.search(r'const groups\s*=\s*\{(.*?)\n\};', html, re.S)
    t = re.search(r'const tools\s*=\s*\[(.*?)\n\];', html, re.S)
    if not g or not t:
        sys.exit('index.html に groups または tools 配列が見つかりません')
    groups = dict(re.findall(r'(\w+)\s*:\s*\{\s*title\s*:\s*"([^"]*)"', g.group(1)))
    tools = []
    for obj in objects(t.group(1)):
        item = {k: field(obj, k) for k in ('section', 'name', 'open', 'repo')}
        missing = [k for k, v in item.items() if not v]
        item['en'] = re.search(r'\ben\s*:\s*true\b', obj) is not None
        if missing:
            sys.exit(f'tools 配列に {"・".join(missing)} が無い項目があります：{item.get("name") or obj[:60]}')
        if item['section'] not in groups:
            sys.exit(f'{item["name"]} の section「{item["section"]}」が groups にありません')
        tools.append(item)
    return groups, tools


def table(groups, tools, head, skip, english):
    rows = [head, '|---|---|---|---|']
    for key, title in groups.items():
        if key in skip:
            continue
        for t in (t for t in tools if t['section'] == key):
            repo = t['repo'].rstrip('/').rsplit('/', 1)[-1]
            url = t['open'] + 'en/' if english and t['en'] else t['open']
            name = t['name'] if not english or t['en'] else f'{t["name"]} (Japanese only)'
            rows.append(f'| {title} | {name} | {url} | [{repo}]({t["repo"]}) |')
    return '\n'.join(rows)


def badge(readme, tools):
    """計算ツールと問題集の数のバッジを書き換える（バッジの無い README はそのまま）"""
    drills = sum(t['section'] == 'drill' for t in tools)
    count = f'{len(tools) - drills} + {drills} drills'
    url = count.replace(' ', '%20')
    return BADGE.sub(lambda m: f'badge/tools-{url}-{m.group(1)}?style=flat" alt="tools {count}"', readme)


def update(index, readme_path, head_row, skip, check):
    name = readme_path.name
    readme = readme_path.read_text(encoding='utf-8')
    if readme.count(START) != 1 or readme.count(END) != 1:
        sys.exit(f'{name} に {START} と {END} を1つずつ置いてください')
    groups, tools = load(index)
    head, rest = badge(readme, tools).split(START)
    _, tail = rest.split(END)
    new = f'{head}{START}\n{table(groups, tools, head_row, skip, bool(skip))}\n{END}{tail}'
    if new == readme:
        print(f'{name} のツール表とバッジは最新です')
        return
    if check:
        sys.exit(f'{name} のツール表かバッジが {index.relative_to(ROOT).as_posix()} とずれています。python tools/make_readme.py を実行してください')
    readme_path.write_text(new, encoding='utf-8', newline='\n')
    print(f'{name} のツール表とバッジを作り直しました')


def main():
    check = '--check' in sys.argv[1:]
    for page in PAGES:
        update(*page, check)


if __name__ == '__main__':
    main()
