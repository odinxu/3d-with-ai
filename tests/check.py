# SPDX-License-Identifier: MIT
"""离线静态检查，只使用 Python 标准库。"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
docs = root / 'docs'
pages = {}


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids, self.links, self.images, self.sections = set(), [], [], []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, attrs['id']
            self.ids.add(attrs['id'])
            if tag == 'section':
                self.sections.append(attrs['id'])
        for attr in ('src', 'href'):
            if attr in attrs:
                url = attrs[attr]
                if tag != 'a':
                    assert not urlsplit(url).scheme and not url.startswith('//'), url
                self.links.append(url)
        if tag == 'img' and 'src' in attrs:
            assert attrs.get('alt', '').strip(), attrs
            self.images.append(attrs['src'])


def check_link(source, url):
    parts = urlsplit(url)
    if parts.scheme in ('https', 'http', 'mailto'):
        return
    assert not parts.scheme and not parts.netloc and not parts.path.startswith('/'), url
    target = (source.parent / unquote(parts.path)).resolve() if parts.path else source
    assert target.is_relative_to(docs if source in pages else root), url
    assert target.exists(), (source, url)
    if target in pages and parts.fragment:
        assert unquote(parts.fragment) in pages[target].ids, (source, url)


forbidden = ('file:' + '///', '/' + 'Users/', '/' + 'home/')
for file in sorted(docs.rglob('*.html')):
    source = file.read_text(encoding='utf-8')
    assert not any(tok in source for tok in forbidden), file
    pages[file] = Page(source)
for file in [*root.glob('*.md'), *root.glob('editorial/*.md'), *root.glob('tools/*.py'), *root.glob('tests/*.py'), *root.glob('docs/assets/*.js'), *root.glob('docs/assets/*.css')]:
    source = file.read_text(encoding='utf-8')
    if file.resolve() == Path(__file__).resolve():
        continue
    assert not any(tok in source for tok in forbidden), file
for file, page in pages.items():
    for url in page.links:
        check_link(file, url)
for file in [*root.glob('*.md'), *root.glob('editorial/*.md')]:
    for url in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
        check_link(file, url)

home = (docs / 'index.html').read_text(encoding='utf-8')
catalog = json.loads(re.search(r'id="course-data">(.*?)</script>', home)[1])
assert len(catalog) == 25
used = set()
for n, entry in enumerate(catalog, 1):
    assert entry['file'] == f'chapters/{n:02}.html'
    file = docs / entry['file']
    page = pages[file]
    source = file.read_text(encoding='utf-8')
    assert f'data-volume="{n}"' in source
    assert entry['sections'] == page.sections, file
    assert set(entry['basic']) <= page.ids
    assert len(page.images) == (8 if n <= 5 else 4), file
    assert source.count('class="study"') == source.count('class="solve"') == 5
    assert source.count('data-answer="1"') == 1
    for url in page.images:
        image = (file.parent / url).resolve()
        used.add(image)
        if image.suffix == '.svg':
            ET.parse(image)
assert used == {p for p in (docs/'assets/images').glob('*/*') if p.is_file() and not p.name.startswith('.')}
print(f'{len(pages)} 个网页、{len(used)} 张静态图、25 册索引、锚点与本地链接通过检查。')
