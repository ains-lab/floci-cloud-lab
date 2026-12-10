"""Check the published Hugo site, including the existing Pages bookmarks."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'docs'
BASE = 'https://ains-lab.github.io/floci-cloud-lab/'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.text = [], set(), []
        self.images = []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag in ('a', 'link') and 'href' in attrs:
            self.links.append(attrs['href'])
        if tag == 'img':
            self.images.append((attrs['src'], attrs.get('alt', '')))

    def handle_data(self, data):
        self.text.append(data)


class PublishedSite(unittest.TestCase):
    def test_overview_and_bookmarks(self):
        for name in ('index.html', 'cloud-map.html', 'build-log.html'):
            self.assertTrue((ROOT / name).is_file(), f'missing published page: {name}')
        home = Page(ROOT / 'index.html')
        for label in ('연결', '실행', '데이터', '조정', '구성·변경', '신원·권한', '관측·복구', '비용·거버넌스', '배포 전 점검', 'S3 → SQS'):
            self.assertIn(label, ' '.join(home.text))
        targets = {urljoin(BASE, link).split('#')[0] for link in home.links}
        for name in ('cloud-map.html', 'build-log.html'):
            self.assertIn(BASE + name, targets)

    def test_portal_navigation(self):
        home = Page(ROOT / 'index.html')
        self.assertIn('categories', home.ids, 'home needs a document directory')
        self.assertIn('site-search-q', home.ids, 'directory needs a search field')
        for name in ('cloud-map.html', 'build-log.html'):
            article = Page(ROOT / name)
            self.assertIn(BASE + '#categories', {urljoin(BASE, x) for x in article.links})
            self.assertIn('TableOfContents', article.ids)
            self.assertTrue(any(x.startswith('#') and x != '#main' for x in article.links))

    def test_install_guide(self):
        for source in ('index.html', 'build-log.html'):
            self.assertIn(BASE + 'install.html', {urljoin(BASE, x) for x in Page(ROOT / source).links})
        guide = Page(ROOT / 'install.html')
        self.assertEqual(len(guide.images), 2)
        for src, alt in guide.images:
            self.assertTrue(alt.strip())
            self.assertTrue((ROOT / src).read_bytes().startswith(b'\x89PNG\r\n\x1a\n'))
        for name in ('namespace', 'isolation', 'values'):
            self.assertIn(BASE + f'install/{name}.yaml', {urljoin(BASE, x) for x in guide.links})

    def test_internal_links_and_anchors(self):
        for path in ROOT.glob('*.html'):
            for link in Page(path).links:
                url = urlsplit(urljoin(BASE + path.name, link))
                if url.netloc != urlsplit(BASE).netloc:
                    continue
                self.assertTrue(url.path.startswith(urlsplit(BASE).path), (path, link))
                target = ROOT / unquote(url.path.removeprefix(urlsplit(BASE).path))
                if target.is_dir():
                    target /= 'index.html'
                self.assertTrue(target.is_file(), (path, link))
                if url.fragment:
                    self.assertIn(unquote(url.fragment), Page(target).ids, (path, link))
