from pathlib import Path
import re
import unittest
from urllib.parse import urljoin
from test_site import BASE, ROOT, Page


class ResourceReference(unittest.TestCase):
    def test_matrix_matches_published_menu_and_pages(self):
        fixture = Path(__file__).with_name('fixtures') / 'resource-matrix.tsv'
        header, *rows = fixture.read_text().splitlines()
        match = re.search(r'@ ([a-f0-9]{40});', header)
        assert match is not None
        pin = match[1]
        index = Page(ROOT / 'resources/index.html')
        self.assertIn('resource-q', index.ids)
        entries = {}
        for line in rows:
            no, name, source = line.split('\t')
            slug = re.sub('[^a-z0-9]+', '-', name.lower()).strip('-')
            entries[f'{slug}.html'] = (no, name, source)
        self.assertEqual(len(entries), 148)
        self.assertEqual(set(entries), {p.name for p in (ROOT / 'resources').glob('*.html') if p.name != 'index.html'})
        nav = [(urljoin(BASE, u), s) for u, s in Page(ROOT / 'index.html').category_links]
        self.assertEqual(nav.count((BASE + 'resources/', None)), 1)
        links = {urljoin(BASE + 'resources/', u) for u in index.links}
        for filename, (no, name, source) in entries.items():
            with self.subTest(name=name):
                self.assertIn(BASE + 'resources/' + filename, links)
                page = Page(ROOT / 'resources' / filename)
                self.assertTrue({'setup', 'use', 'apply', 'sources'} <= page.ids)
                self.assertIn(name, page.text)
                self.assertTrue(any(u.startswith(f'https://github.com/floci-io/floci/blob/{pin}/docs/services/' + source.split('#')[0]) for u in page.links))
                self.assertEqual([(u, s) for u, s in page.category_links if s == 'location'], [('/floci-cloud-lab/resources/', 'location')])
        for anchor in ('connect', 'run', 'data', 'coordinate', 'configure', 'protect', 'observe', 'govern'):
            self.assertIn(anchor, index.ids)
