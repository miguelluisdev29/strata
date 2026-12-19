import subprocess
import tempfile
import unittest
from pathlib import Path
from strata import history, render


class TestHistory(unittest.TestCase):
    def test_git(self):
        with tempfile.TemporaryDirectory() as tmp:
            def git(*args):
                subprocess.run(["git", "-C", tmp, "-c", "user.name=Test",
                                "-c", "user.email=test@localhost", *args],
                               check=True, capture_output=True)
            git("init")
            path = Path(tmp, "ação test.txt")
            path.write_bytes(b"first\n")
            git("add", ".")
            git("commit", "-m", "</script>")
            path.unlink()
            git("commit", "-am", "delete")
            commits = history(tmp)
            self.assertEqual(commits[0]["files"], [[path.name, 1, 0]])
            self.assertEqual(history(tmp, 1)[0]["files"], [[path.name, 0, 1]])
            self.assertNotIn("</script>", render("test", commits).split("const data = ")[1].split(";")[0])
