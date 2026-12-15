"""QA for release tools; all mutations are confined to temporary fixtures."""
import contextlib
import hashlib
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from update_manifest import update


def digest(data):
    return hashlib.sha256(data).hexdigest()


class ManifestTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.a = self.root / 'a.txt'
        self.b = self.root / 'b.txt'
        self.a.write_bytes(b'old A')
        self.b.write_bytes(b'old B')
        self.manifest = self.root / 'SHA256SUMS.txt'
        self.manifest.write_text(f'{digest(b"old A")}  a.txt\n{digest(b"old B")}  b.txt\n', encoding='utf-8')

    def refresh(self, *names):
        with contextlib.redirect_stdout(io.StringIO()):
            update(self.root, names)

    def test_explicit_update_preserves_other_entry(self):
        self.a.write_bytes(b'new A')
        self.refresh('a.txt')
        self.assertEqual(self.manifest.read_text(), f'{digest(b"new A")}  a.txt\n{digest(b"old B")}  b.txt\n')

    def test_unexpected_change_refused_without_write(self):
        original = self.manifest.read_bytes()
        self.a.write_bytes(b'new A')
        self.b.write_bytes(b'unexpected B')
        with self.assertRaisesRegex(ValueError, 'Unexpected change'):
            self.refresh('a.txt')
        self.assertEqual(self.manifest.read_bytes(), original)

    def test_new_explicit_file_added(self):
        (self.root / 'c.txt').write_bytes(b'C')
        self.refresh('c.txt')
        self.assertIn(f'{digest(b"C")}  c.txt\n', self.manifest.read_text())

    def test_missing_file_refused(self):
        original = self.manifest.read_bytes()
        self.b.unlink()
        with self.assertRaises(ValueError):
            self.refresh('a.txt')
        self.assertEqual(self.manifest.read_bytes(), original)

    def test_invalid_paths_refused(self):
        original = self.manifest.read_bytes()
        (self.root / 'alias.txt').symlink_to(self.a)
        for name in ('../escape', '/absolute', '.git/config', 'SHA256SUMS.txt', 'alias.txt'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.refresh(name)
            self.assertEqual(self.manifest.read_bytes(), original)

    def test_duplicate_manifest_entry_refused(self):
        original = self.manifest.read_bytes()
        self.manifest.write_bytes(original + original.splitlines(keepends=True)[0])
        malformed = self.manifest.read_bytes()
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            self.refresh('a.txt')
        self.assertEqual(self.manifest.read_bytes(), malformed)

    def test_idempotent_no_rewrite(self):
        self.refresh('a.txt')
        before = self.manifest.stat()
        content = self.manifest.read_bytes()
        self.refresh('a.txt')
        self.assertEqual(self.manifest.read_bytes(), content)
        self.assertEqual(self.manifest.stat().st_ino, before.st_ino)
        self.assertEqual(self.manifest.stat().st_mtime_ns, before.st_mtime_ns)


class StudioSyncTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'ops').mkdir()
        self.script = self.root / 'ops/sync_studio.py'
        shutil.copyfile(Path(__file__).with_name('sync_studio.py'), self.script)
        self.index = self.root / 'index.html'
        self.index.write_text('before\nconst STUDIO_HTML="old";\nafter\n', encoding='utf-8')
        (self.root / 'AcroGraph_Flyer_Studio_v013_preview.html').write_text('<script>"hello"</script>\u2028\u2029', encoding='utf-8')

    def run_sync(self, *args):
        return subprocess.run([sys.executable, str(self.script), *args], capture_output=True, text=True, timeout=10)

    def test_stale_check_fails_without_writing(self):
        before = self.index.read_bytes()
        result = self.run_sync('--check')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.index.read_bytes(), before)

    def test_regenerate_then_check_preserves_surrounding_html(self):
        result = self.run_sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        content = self.index.read_text()
        self.assertTrue(content.startswith('before\n'))
        self.assertTrue(content.endswith('\nafter\n'))
        self.assertIn(r'\u003c/script>', content)
        self.assertIn(r'\u2028\u2029', content)
        self.assertEqual(self.run_sync('--check').returncode, 0)
        self.assertEqual(self.index.read_text(), content)

    def test_duplicate_declaration_refused_without_write(self):
        self.index.write_text('const STUDIO_HTML="a";\nconst STUDIO_HTML="b";\n')
        before = self.index.read_bytes()
        self.assertNotEqual(self.run_sync().returncode, 0)
        self.assertEqual(self.index.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
