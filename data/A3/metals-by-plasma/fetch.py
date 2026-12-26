"""Fetch the method into a folder that you name, and compare the two typings of its rows.

    python fetch.py FOLDER    fetch and compare
    python fetch.py --check   compare only, without the network

The method is a PDF in the public domain. The numbers were typed by hand from its text, so this program does not write them.
"""

import hashlib
import sys
import urllib.request
from pathlib import Path

URL = "https://www.epa.gov/sites/default/files/2015-08/documents/method_200-7_rev_5_2001.pdf"
SUM = "5affbd44449e91a4e69288cb2ae12da1a73b9fe64be901d0231036e9764c15e8"

here = Path(__file__).parent
assert (here / "extract/lines.csv").read_text() == (here / "typed-again/lines.csv").read_text(), "the two typings differ"
print("the two typings agree")
if len(sys.argv) > 1 and sys.argv[1] != "--check":
    request = urllib.request.Request(URL, headers={"User-Agent": "textbook-check/1.0"})
    body = urllib.request.urlopen(request, timeout=60).read()
    print("the same file" if hashlib.sha256(body).hexdigest() == SUM else "the file has changed since 2026-12-24")
    (Path(sys.argv[1]) / "method-200-7.pdf").write_bytes(body)
