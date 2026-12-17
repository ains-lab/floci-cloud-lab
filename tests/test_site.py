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
        self.images, self.category_links = [], []
        self.in_categories = False
        self.scripts = {}
        self.current_script = None
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'code' and 'data-script' in attrs:
            self.current_script = attrs['data-script']
            self.scripts[self.current_script] = ''
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'nav':
            self.in_categories = attrs.get('aria-label') == '문서 카테고리'
        if tag == 'a' and self.in_categories:
            self.category_links.append((attrs['href'], attrs.get('aria-current')))
        if tag in ('a', 'link') and 'href' in attrs:
            self.links.append(attrs['href'])
        if tag == 'img':
            self.images.append((attrs['src'], attrs.get('alt', '')))

    def handle_data(self, data):
        self.text.append(data)
        if self.current_script is not None:
            self.scripts[self.current_script] += data

    def handle_endtag(self, tag):
        if tag == 'code':
            self.current_script = None
        if tag == 'nav':
            self.in_categories = False


class PublishedSite(unittest.TestCase):
    def test_lab_scripts_inline_match_downloads(self):
        for path in sorted(ROOT.glob('lab-*.html')):
            with self.subTest(page=path.name):
                number = int(path.stem.split('-')[1])
                if number == 1:
                    files = ['01-s3-sqs.sh']
                elif number == 78:  # 오프라인 심사 활동지는 실행 코드가 없다.
                    self.assertIn('worksheet', Page(path).ids)
                    continue
                elif number == 79:
                    files = ['series/79-posture.py']
                elif number in (2, 3):
                    files = ['photo-runtime/lab.py', 'photo-runtime/bootstrap']
                else:
                    files = ['series/' + path.stem.removeprefix('lab-') + '.py', 'series/floci_lab.py']
                if number in (49, 50, 51, 52):
                    files.append('series/ai_local.py')
                if number == 75:
                    files.append('series/75-worker.py')
                page = Page(path)
                self.assertIn('scripts', page.ids)
                self.assertIn('#scripts', page.links)
                self.assertEqual(set(page.scripts), set(files))
                for name in files:
                    source = (ROOT.parent / 'static/labs' / name).read_bytes()
                    self.assertEqual(page.scripts[name].encode(), source)
                    self.assertEqual((ROOT / 'labs' / name).read_bytes(), source)
                    self.assertIn(BASE + 'labs/' + name, {urljoin(BASE + path.name, u) for u in page.links})

    def test_overview_and_bookmarks(self):
        for name in ('index.html', 'cloud-map.html', 'build-log.html'):
            self.assertTrue((ROOT / name).is_file(), f'missing published page: {name}')
        home = Page(ROOT / 'index.html')
        for label in ('연결', '실행', '데이터', '조정', '구성·변경', '신원·권한', '관측·복구', '비용·거버넌스', '배포 전 점검', 'S3 → SQS'):
            self.assertIn(label, ' '.join(home.text))
        targets = {urljoin(BASE, link).split('#')[0] for link in home.links}
        for name in ('cloud-map.html', 'build-log.html'):
            self.assertIn(BASE + name, targets)

    def test_learning_path_in_navigation(self):
        expected = ['cloud-map.html', 'aws-lab-scope.html', 'install.html', 'labs/',
                    'aws-service-catalog.html', 'resources/', 'build-log.html']
        for name in ('index.html', 'labs/index.html', 'resources/s3.html'):
            nav = Page(ROOT / name).category_links
            self.assertEqual([urljoin(BASE + name, u) for u, _ in nav], [BASE + p for p in expected])

    def test_learning_tracks_reach_every_lesson_in_order(self):
        import re
        home = Page(ROOT / 'index.html')
        labs = Page(ROOT / 'labs/index.html')
        html = (ROOT / 'labs/index.html').read_text()
        chapters = ['basics', 'operations', 'patterns', 'cases', 'exam', 'projects', 'governance']
        starts = [1, 13, 23, 48, 59, 74, 77]
        for section, start in zip(chapters, starts):
            target = BASE + 'labs/#' + section
            self.assertIn(target, {urljoin(BASE, u) for u in home.links})
            self.assertIn(target, {urljoin(BASE + 'labs/', u) for u in labs.links})
            chapter = html.split(f'id="{section}"', 1)[1]
            first = re.findall(r'<h3><a href="([^"]+)"', chapter)[0]
            self.assertTrue(urljoin(BASE, first).startswith(BASE + f'lab-{start:02}-'), section)
        rows = re.findall(r'<h3><a href="([^"]+)"', html)
        files = sorted(ROOT.rglob('lab-*.html'), key=lambda p: int(p.stem.split('-')[1]))
        self.assertEqual([urljoin(BASE + 'labs/', u) for u in rows],
                         [BASE + p.relative_to(ROOT).as_posix() for p in files])

    def test_professional_guide_is_reachable_outside_numbered_labs(self):
        url = BASE + 'sap-c03.html'
        for path in ('index.html', 'labs/index.html'):
            self.assertIn(url, {urljoin(BASE + path, link) for link in Page(ROOT / path).links})
        guide = Page(ROOT / 'sap-c03.html')
        cases = {f'case-{i}' for i in range(1, 16)}
        self.assertEqual({i for i in guide.ids if i.startswith('case-')}, cases)
        self.assertTrue({'#' + i for i in cases} <= set(guide.links))
        self.assertIn('SAP-C03', ''.join(guide.text))

    def test_learning_shortcuts_keep_topic_bookmarks(self):
        labs = Page(ROOT / 'labs/index.html')
        for topic in ('architecture-patterns', 'domains', 'ai-patterns', 'field-patterns',
                      'aws-practices', 'saa', 'capstones'):
            self.assertIn(topic, labs.ids)
            self.assertIn('#' + topic, labs.links)
        home = Page(ROOT / 'index.html')
        self.assertIn('ops-patterns', home.ids)
        self.assertIn('사진-앱에서-서비스를-함께-쓰는-네-가지-이유', home.ids)
        for number in (1, 2, 3):
            lesson = next(ROOT.glob(f'lab-{number:02}-*.html'))
            self.assertIn(BASE + lesson.name, {urljoin(BASE, u) for u in home.links})

    def test_portal_navigation(self):
        home = Page(ROOT / 'index.html')
        self.assertIn('categories', home.ids, 'home needs a document directory')
        self.assertIn('site-search-q', home.ids, 'directory needs a search field')
        for name in ('cloud-map.html', 'build-log.html'):
            article = Page(ROOT / name)
            self.assertIn(BASE + '#categories', {urljoin(BASE, x) for x in article.links})
            self.assertIn('TableOfContents', article.ids)
            self.assertTrue(any(x.startswith('#') and x != '#main' for x in article.links))

    def test_labs_are_grouped_under_one_menu(self):
        group = ROOT / 'labs/index.html'
        self.assertTrue(group.is_file(), 'missing 실습 section index')
        lesson = 'lab-01-s3-sqs.html'  # preserve the published bookmark and its fragments
        for path, current in [('index.html', None), ('labs/index.html', 'page'), (lesson, 'location')]:
            page = Page(ROOT / path)
            nav = [(urljoin(BASE + path, url), state) for url, state in page.category_links]
            self.assertEqual([s for u, s in nav if u == BASE + 'labs/'], [current])
            self.assertNotIn(BASE + lesson, [u for u, _ in nav])
        # The reference grid needs three cells: number, document, open link. A lone
        # entry-body lands in the narrow number column instead of the text column.
        self.assertRegex(group.read_text(), r'(?s)<li class="entry">\s*<div class="entry-meta"[^>]*>.*?</div>\s*<div class="entry-body">.*?</div>\s*<a class="entry-arrow"')
        self.assertIn(BASE + lesson, {urljoin(BASE + 'labs/', u) for u in Page(group).links})
        lesson_page = Page(ROOT / lesson)
        self.assertIn('event', lesson_page.ids)
        self.assertIn('← 실습 목록', lesson_page.text)

    def test_photo_series_in_order_with_evidence(self):
        names = ['lab-01-s3-sqs.html', 'lab-02-thumbnail.html', 'lab-03-retry.html']
        group = Page(ROOT / 'labs/index.html')
        links = [urljoin(BASE + 'labs/', href) for href in group.links]
        for name in names:
            self.assertIn(BASE + name, links)
        self.assertEqual(sorted(names, key=lambda n: links.index(BASE + n)), names)
        trace = (ROOT / 'labs/photo-runtime/run.txt').read_text()
        for name, image, verdict in zip(names[1:], ['lab02-flow.svg', 'lab03-flow.svg'],
                ['PNG photos/first.png 128x80 -> thumbs/first.png 32x20; pixels match',
                 'REDRIVE: same S3 event; source and DLQ empty']):
            page = Page(ROOT / name)
            self.assertIn('result', page.ids)
            self.assertTrue(any(src.endswith(image) and alt for src, alt in page.images))
            self.assertNotIn(BASE + name, [urljoin(BASE, u) for u, _ in page.category_links])
            self.assertIn(verdict, trace)
            self.assertIn(verdict, ''.join(page.text))
        for marker in ('SAME KEY: function denied', 'OUTPUT BEFORE REDRIVE: 404', 'GUEST_LAB_EXIT=0'):
            self.assertIn(marker, trace)

    def test_followup_lessons_publish_reproducible_evidence(self):
        group = Page(ROOT / 'labs/index.html')
        published = [urljoin(BASE + 'labs/', u) for u in group.links]
        positions = []
        for number in range(4, 78):
            found = list(ROOT.glob(f'lab-{number:02}-*.html'))
            self.assertEqual(len(found), 1, f'missing or duplicate lab {number}')
            page = Page(found[0]); tag = found[0].stem.removeprefix('lab-')
            positions.append(published.index(BASE + found[0].name))
            trace = (ROOT / 'labs/series' / (tag + '.txt')).read_text()
            for marker in (' KST]', 'PASS:', 'CLEAN:'):
                self.assertIn(marker, trace)
                self.assertIn(marker, ''.join(page.text))
            for asset in ('floci_lab.py', tag + '.py', tag + '.txt'):
                link = 'labs/series/' + asset
                self.assertIn(BASE + link, {urljoin(BASE + found[0].name, u) for u in page.links})
                self.assertEqual((ROOT / link).read_bytes(), (ROOT.parent / 'static' / link).read_bytes())
        self.assertEqual(positions, sorted(positions))

    def test_capstone_directory_and_dashboard(self):
        from xml.etree import ElementTree
        group = Page(ROOT / 'labs/index.html')
        self.assertIn('capstones', group.ids)
        for tag in ('74-ha-checkout', '75-serverless-orders', '76-lake-to-dashboard'):
            page = Page(ROOT / ('lab-' + tag + '.html'))
            self.assertTrue(any(src.endswith('/' + tag + '.svg') and alt for src, alt in page.images))
            self.assertIn('aws', page.ids)
        report = 'labs/series/76-sales-dashboard.html'
        self.assertIn(BASE + report, {urljoin(BASE, u) for u in page.links})
        content = (ROOT / report).read_bytes()
        self.assertEqual(content, (ROOT.parent / 'static' / report).read_bytes())
        doc = ElementTree.fromstring(content)
        self.assertEqual([c.text for c in doc.findall('.//tfoot/tr/td')], ['5', '75,000'])
        self.assertEqual(len(doc.findall('.//tbody/tr')), 3)

    def test_complete_service_catalog(self):
        name = 'aws-service-catalog.html'
        self.assertTrue((ROOT / name).is_file(), 'missing complete catalog')
        page = Page(ROOT / name)
        prefix = 'https://github.com/floci-io/floci/blob/c4c3208ee64cb3a24ebfa4f9a4daae183a712be6/docs/services/'
        sources = [url for url in page.links if url.startswith(prefix) and 'index.md' not in url]
        self.assertEqual(len(sources), 146)
        self.assertEqual(len(set(sources)), 146, 'duplicate service entry')
        for group in ('connect', 'run', 'data', 'coordinate', 'configure', 'protect', 'observe', 'govern'):
            self.assertIn(group, page.ids)
            self.assertIn('#' + group, page.links)
        for entry in ('index.html', 'aws-lab-scope.html'):
            self.assertIn(BASE + name, {urljoin(BASE, x) for x in Page(ROOT / entry).links})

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
        for path in ROOT.rglob('*.html'):
            for link in Page(path).links:
                url = urlsplit(urljoin(BASE + path.relative_to(ROOT).as_posix(), link))
                if url.netloc != urlsplit(BASE).netloc:
                    continue
                self.assertTrue(url.path.startswith(urlsplit(BASE).path), (path, link))
                target = ROOT / unquote(url.path.removeprefix(urlsplit(BASE).path))
                if target.is_dir():
                    target /= 'index.html'
                self.assertTrue(target.is_file(), (path, link))
                if url.fragment:
                    self.assertIn(unquote(url.fragment), Page(target).ids, (path, link))
