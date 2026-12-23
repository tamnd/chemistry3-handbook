"""Tests of tools/data_check.py on a small data folder in a temporary folder: python tools/test_data_check.py"""

import contextlib
import io
import os
import tempfile
import unittest

import data_check

TABLE = "T_C,k\n25,0.002\n35,0.008\n"
GOOD = {
    "fetch.py": "import sys\nsys.exit(0 if sys.argv[1:] == ['--check'] else 1)\n",
    "LICENSE.md": "# Licence\n\nRead on 2026-12-22. The paper is in the public domain.\n",
    "CITATION.md": "# Citation\n\nA paper, doi:10.1000/1.\n\n## Uncertainty\n\nAbout 2 percent.\n",
    "SHA256SUMS": "0" * 64 + "  paper.pdf\n",
    "extract/k.csv": TABLE,
    "typed-again/k.csv": TABLE,
}
SET = "data/P2/a-paper-1921"


class DataFolders(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = tmp.name
        self.make(SET)

    def make(self, where):
        for name, text in GOOD.items():
            self.write(name, text, where)
        self.sums(where)

    def path(self, name, where=SET):
        return os.path.join(self.root, where, name)

    def write(self, name, text, where=SET):
        os.makedirs(os.path.dirname(self.path(name, where)), exist_ok=True)
        with open(self.path(name, where), "w", encoding="utf-8") as f:
            f.write(text)

    def sums(self, where=SET):
        self.assertEqual(data_check.main(["--sums", os.path.join(self.root, where)]), 0)

    def check(self):
        err = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            code = data_check.main(["--root", self.root])
        self.assertEqual(code, 1 if err.getvalue() else 0)
        return err.getvalue()

    def fails(self, text):
        got = self.check()
        self.assertEqual(got.count("\n"), 1, got)
        self.assertIn(text, got)

    def test_a_good_folder(self):
        self.assertEqual(self.check(), "")

    def test_a_folder_with_no_licence(self):
        os.remove(self.path("LICENSE.md"))
        self.fails(SET + ": no LICENSE.md")

    def test_a_licence_that_says_nothing(self):
        self.write("LICENSE.md", "# Licence\n\nRead on 2026-12-22.\n")
        self.fails("say what the licence is")
        self.write("LICENSE.md", "# Licence\n\nThe paper is in the public domain, we think.\n")
        self.fails("say when the licence was read")
        self.write("LICENSE.md", "Read on 2026-13-22. The paper is in the public domain.\n")
        self.fails("is not a date")

    def test_the_other_files(self):
        for name in ("fetch.py", "CITATION.md", "SHA256SUMS"):
            os.rename(self.path(name), self.path("../" + name))
            self.assertIn("no " + name, self.check())
            os.rename(self.path("../" + name), self.path(name))
        self.write("paper.pdf", "a scan")
        self.fails("paper.pdf does not belong")

    def test_the_citation(self):
        self.write("CITATION.md", "A paper, doi:10.1000/1.\n\n## Uncertainty\n\n## Files\n\nOne.\n")
        self.fails("how good the numbers are")
        self.write("CITATION.md", "A paper.\n\n## Uncertainty\n\nAbout 2 percent.\n")
        self.fails("the address of the source")

    def test_a_number_that_changed(self):
        self.write("extract/k.csv", TABLE.replace("0.002", "0.003"))
        self.write("typed-again/k.csv", TABLE.replace("0.002", "0.003"))
        got = self.check()
        self.assertIn("extract/k.csv: the file is not the one of SHA256SUMS", got)
        self.assertIn("typed-again/k.csv: the file is not the one of SHA256SUMS", got)

    def test_two_typings_that_differ(self):
        self.write("typed-again/k.csv", TABLE.replace("0.008", "0.003"))
        self.sums()
        self.fails("line 3 is '35,0.003', and extract/k.csv has '35,0.008'")

    def test_the_sums(self):
        self.write("SHA256SUMS", "")
        self.sums()
        self.fails("the source has no checksum")
        self.write("SHA256SUMS", GOOD["SHA256SUMS"] + "0" * 64 + "  extract/gone.csv\nabc k.csv\n")
        got = self.check()
        for text in ("there is no file extract/gone.csv", "line 3 is not a checksum", "extract/k.csv is missing"):
            self.assertIn(text, got)

    def test_a_large_extract(self):
        self.write("extract/big.txt", "x" * data_check.LIMIT)
        self.sums()
        self.fails("the limit is 2000000")

    def test_raw_files_keep_their_faults(self):
        self.write("raw/run.csv", "min;A\n1.091.667;0,5;;\n")
        self.fails("raw/run.csv is missing")
        self.sums()
        self.assertEqual(self.check(), "")
        for name in ("extract/k.csv", "typed-again/k.csv"):
            os.remove(self.path(name))
        self.sums()
        self.assertEqual(self.check(), "")
        self.write("raw/run.csv", "min;A\n1.091667;0,5;;\n")
        self.fails("raw/run.csv: the file is not the one of SHA256SUMS")
        os.remove(self.path("raw/run.csv"))
        self.sums()
        self.fails("no file in extract/ or raw/")

    def test_a_table_with_a_hole(self):
        for name in ("extract/k.csv", "typed-again/k.csv"):
            self.write(name, TABLE + "45\n")
        self.sums()
        self.assertIn("extract/k.csv: row 3 has 1 cells, and the header has 2", self.check())

    def test_the_numbers_do_not_fit(self):
        self.write("fetch.py", "import sys\nprint('fault: the average')\nsys.exit(1)\n")
        self.fails("fetch.py --check fails: fault: the average")

    def test_the_names(self):
        self.make("data/P1/a-paper-1921")
        self.fails("has the same name")
        self.make("data/p3/b")
        self.assertIn("data/p3: the name of the folder is the code of a volume", self.check())


if __name__ == "__main__":
    unittest.main()
