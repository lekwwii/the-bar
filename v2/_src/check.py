"""Static regression checks. Run from a checkout containing the original assets/."""
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from build import ROOT, PAGES, EVENTS, filename, render
import re


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.tags = Counter()
        self.ids = set()
        self.refs = []
        self.lang = None
        self.noindex = False
        self.alternate = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags[tag] += 1
        props = dict(attrs)
        if 'id' in props:
            assert props['id'] not in self.ids, (self.path, props['id'])
            self.ids.add(props['id'])
        if tag == 'html':
            self.lang = props['lang']
        if tag == 'img':
            assert 'alt' in props
        if tag == 'meta' and props.get('name') == 'robots':
            self.noindex = 'noindex' in props['content']
        if tag == 'link' and props.get('rel') == 'alternate':
            self.alternate = (props['hreflang'],props['href'])
        if tag == 'video':
            for orientation in ('mobile', 'desktop'):
                for fmt in ('mp4', 'webm'):
                    self.refs.append(props['data-base'] + f'hero-{orientation}.{fmt}')
        for attr in ('src', 'href', 'srcset'):
            if attr in props:
                self.refs.append(props[attr])


pages = {}
for en in (False, True):
    for key in PAGES:
        file = ROOT / ('en' if en else '') / filename(key,en)
        assert file.read_text(encoding='utf-8') == render(key,en), f'Regenerate {file}'
        page = pages[file] = Page(file)
        assert page.lang == ('en' if en else 'cs')
        assert page.noindex and all(page.tags[tag] == 1 for tag in ('title','main','h1','header','footer','dialog'))
        lang, relative = ('cs','../') if en else ('en','en/')
        assert page.alternate == (lang, relative + filename(key,not en))
        if key in EVENTS:
            calls = [urlsplit(ref) for ref in page.refs if urlsplit(ref).path == filename('poptavka',en)]
            assert calls and all(ref.query == 'event=' + key for ref in calls)
for path,page in pages.items():
    for ref in page.refs:
        url = urlsplit(ref)
        if url.scheme in ('https','tel','mailto'):
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        assert target.is_file() and target.stat().st_size, (path, target)
        if url.fragment:
            assert url.fragment in pages[target].ids, (ref, path)
css = (ROOT / 'style.css').read_text(encoding='utf-8')
for ref in re.findall(r'url\("([^"]+)"\)', css):
    assert (ROOT / ref).is_file()
print(f'{len(pages)} pages, {sum(len(page.refs) for page in pages.values())} references checked.')
