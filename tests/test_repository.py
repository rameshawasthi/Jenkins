"""Offline checks: parse application Python without importing or running it."""
import ast
import pathlib
import tokenize
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class RepositoryTests(unittest.TestCase):
    def test_python_source_parses(self):
        paths = [ROOT / "manage.py"]
        for directory in ("api", "notesapp"):
            paths.extend((ROOT / directory).rglob("*.py"))
        self.assertGreater(len(paths), 1)
        for path in paths:
            with self.subTest(path=path.relative_to(ROOT)):
                with tokenize.open(path) as source:
                    ast.parse(source.read(), filename=str(path))

    def test_local_image_is_consistent(self):
        pipeline = (ROOT / "Jenkinsfile").read_text()
        compose = (ROOT / "docker-compose.yml").read_text()
        self.assertIn('checkout scm', pipeline)
        self.assertIn('notes-app:$BUILD_NUMBER', pipeline)
        self.assertIn('name: \'PUBLISH_IMAGE\', defaultValue: false', pipeline)
        self.assertIn('--password-stdin', pipeline)
        self.assertIn('image: notes-app:', compose)
        self.assertIn('127.0.0.1:8000:8000', compose)

    def test_database_and_environment_excluded(self):
        patterns = (ROOT / ".dockerignore").read_text().splitlines()
        for pattern in (".git", ".env", ".env.*", "*.sqlite3"):
            self.assertIn(pattern, patterns)

if __name__ == "__main__":
    unittest.main()
