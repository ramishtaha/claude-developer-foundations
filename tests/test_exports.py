import importlib.util
from pathlib import Path
import tempfile
import unittest
from test_content import sample

ROOT = Path(__file__).resolve().parents[1]


class ExportTests(unittest.TestCase):
    def test_generated_chapter_hides_answers_and_detects_staleness(self):
        path = ROOT / 'scripts' / 'export_chapters.py'
        self.assertTrue(path.exists(), 'chapter exporter missing')
        spec = importlib.util.spec_from_file_location('exporter', path)
        exporter = importlib.util.module_from_spec(spec); spec.loader.exec_module(exporter)
        lesson = sample()
        lesson['prediction']['answer'] = 'PREDICTION_SECRET'
        lesson['theory_markdown'] = '## A real heading\n\nRead [docs].\n\n<script>never()</script>\n\n```python\nprint(1 < 2)\n```'
        text = exporter.chapter(lesson)
        self.assertIn('## A real heading', text)
        self.assertNotIn('<script>', text)
        self.assertIn('print(1 < 2)', text)
        self.assertIn('[docs]: https://example.org/docs', text)
        self.assertLess(text.index('<details>'), text.index('PREDICTION_SECRET'))
        self.assertIn('## Main lab', text)
        self.assertIn('Supplemental concept check', text)
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            self.assertTrue(exporter.sync([lesson], output, write=False))
            self.assertEqual(exporter.sync([lesson], output, write=True), [])
            self.assertEqual(exporter.sync([lesson], output, write=False), [])
            (output / 'lessons' / 'test.md').write_text('stale')
            self.assertEqual(exporter.sync([lesson], output, write=False), ['lessons/test.md'])
