"""Offline regression tests for research provenance gates, not lesson behavior.

Run from the repository root: python -m unittest discover -s research -p 'test_verify_research.py' -v
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class ProvenanceVerifierTests(unittest.TestCase):
    def setUp(self):
        # Respect the task's scratch root; never copy or modify lesson directories.
        self.temporary = tempfile.TemporaryDirectory(
            prefix='research-provenance-test-', dir=os.environ.get('TMPDIR'))
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        original = Path(__file__).resolve().parent
        shutil.copytree(original, self.root / 'research', ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copy2(original.parent / 'COURSE-CONTRACT.md', self.root)

    def run_verifier(self):
        return subprocess.run([sys.executable, '-B', 'research/verify_research.py'],
                              cwd=self.root, text=True, capture_output=True, timeout=30)

    def change_manifest(self, callback):
        path = self.root / 'research/source-manifest.json'
        data = json.loads(path.read_text())
        callback(data)
        path.write_text(json.dumps(data))

    def assert_rejected(self, message):
        result = self.run_verifier()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)

    def test_complete_public_pack_passes(self):
        result = self.run_verifier()
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data['pedagogy_original_sources_mapped'], 28)
        self.assertEqual(data['raw_source_hash_and_verbatim_checks'], 0)

    def test_unknown_pedagogy_citation_rejected(self):
        path = self.root / 'research/pedagogy.md'
        path.write_text(path.read_text().replace('[84]', '[9999]', 1))
        self.assert_rejected('unknown citation in research/pedagogy.md')

    def test_wrong_pedagogy_source_link_rejected(self):
        path = self.root / 'research/pedagogy.md'
        text = path.read_text()
        body, sources = text.split('## Sources', 1)
        sources = sources.replace('https://api.vultrinference.com/docs/get-started/sdks.md',
                                  'https://example.invalid/wrong-source', 1)
        path.write_text(body + '## Sources' + sources)
        self.assert_rejected('bibliography URL mismatch in research/pedagogy.md')

    def test_missing_provider_metadata_rejected(self):
        self.change_manifest(lambda data: data['sources'][83]['retrieval'].pop('raw_sha256'))
        self.assert_rejected('raw_sha256')

    def test_unmapped_original_source_rejected(self):
        self.change_manifest(lambda data: data['pedagogy_provenance']['mapping'].pop())
        self.assert_rejected('pedagogy source mapping incomplete')

    def test_converter_claim_hash_mismatch_rejected(self):
        self.change_manifest(lambda data: data['sources'][88]['claim_binding'].__setitem__(
            'raw_sha256', '0' * 64))
        self.assert_rejected('converter claim/file hash mismatch')

    def test_mutable_converter_url_rejected(self):
        # Keep the ledger and document bibliography synchronized with the deliberately
        # wrong URL so rejection specifically proves the commit-pin check.
        old = 'https://raw.githubusercontent.com/decolua/9router/971ae6389bbb9a0e19e6f099f5353cc8d30f86a6/'
        new = 'https://raw.githubusercontent.com/decolua/9router/master/'
        for relative in ['research/source-manifest.json', 'research/ledger.json',
                         'COURSE-CONTRACT.md', 'research/pedagogy.md', 'research/EXAM-RESEARCH.md']:
            path = self.root / relative
            path.write_text(path.read_text().replace(old, new))
        self.assert_rejected('converter URL not commit-pinned')

    def test_empty_provider_evidence_rejected(self):
        self.change_manifest(lambda data: data['sources'][85].__setitem__('evidence_snippets', []))
        self.assert_rejected('missing public evidence')


if __name__ == '__main__':
    unittest.main()
