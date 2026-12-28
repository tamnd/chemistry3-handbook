#!/usr/bin/env python3
"""Compare the two typings of Table 3 of an open study of an enzyme in beads, and work out the numbers of lab:pel-beads-with-enzyme.

usage:
  python3 -I fetch.py            print the numbers of the lab
  python3 -I fetch.py --check    the same, for the check of the data folders; no network
  python3 -I fetch.py FOLDER     also write the article there, as the text file of Europe PMC (CC BY 3.0)
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4334939/fullTextXML"
SUM = "3e6a3ba7e3e20c62cec3960734a9fd2fc94355c8856e15bc64907a78773953d7"
HERE = os.path.dirname(os.path.abspath(__file__))


def text(folder):
    with open(os.path.join(HERE, folder, "beads.csv"), encoding="utf-8") as f:
        return f.read()


def share(p):
    """The effectiveness factor of a sphere with p = (R/3) sqrt(k/D)."""
    return (1 / math.tanh(3 * p) - 1 / (3 * p)) / p


def halve(f, a, b):
    for _ in range(200):
        m = (a + b) / 2
        a, b = (m, b) if (f(m) > 0) == (f(a) > 0) else (a, m)
    return (a + b) / 2


first = text("extract")
assert first == text("typed-again"), "the two typings differ"
v = {r["quantity"]: float(r["value"]) for r in csv.DictReader(x for x in first.splitlines() if x[0] != "#")}
k, eta, phi, d, width = (v[n] for n in ("rate_constant", "effectiveness_factor", "thiele_modulus", "effective_diffusivity", "bead_width"))
d *= 100                                                                      # from cm2/s to mm2/s
reach = math.sqrt(d / k)
half = halve(lambda p: share(p) - 0.95, 0.01, 1)
print("share from the modulus:", round(share(phi), 4))
print("modulus from the share:", round(halve(lambda p: share(p) - eta, 0.1, 5), 3))
print("reach in mm:", round(reach, 3), " width in mm from the modulus:", round(6 * phi * reach, 2))
print("coefficient in 1e-6 cm2/s for 3.1, 3.2 and 3.3 mm:", [round(k * (w / 6 / phi) ** 2 * 1e4, 2) for w in (3.1, 3.2, 3.3)])
print("modulus for 95 percent:", round(half, 4), " width in mm:", round(6 * half * reach, 2))
assert round(share(phi), 3) == eta
assert round(reach, 2) == 0.44 and round(6 * phi * reach, 1) == width
assert [round(k * (w / 6 / phi) ** 2 * 1e4, 1) for w in (3.1, 3.2, 3.3)] == [2.5, 2.7, 2.9]
assert round(half, 2) == 0.30 and round(6 * half * reach, 1) == 0.8
if len(sys.argv) > 1 and sys.argv[1] != "--check":
    request = urllib.request.Request(URL, headers={"User-Agent": "textbook-check/1.0"})
    body = urllib.request.urlopen(request, timeout=60).read()
    print("the same file" if hashlib.sha256(body).hexdigest() == SUM else "the file has changed since 2026-12-28")
    with open(os.path.join(sys.argv[1], "enzyme-beads.xml"), "wb") as f:
        f.write(body)
