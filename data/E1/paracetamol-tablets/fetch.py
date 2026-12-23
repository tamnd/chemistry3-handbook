"""Get the two tables of a paper on six paracetamol tablets, and check the extract.

The paper is Marisa and others 2024, https://doi.org/10.1155/2024/9437835, read as XML at Europe PMC. Its first table has the time after which a tablet has fallen apart, and its fourth table has the share that has gone into solution. The names of the products are not kept: they are the letters A to F, in the order of the tables.

usage:
  python3 -I fetch.py           fetch the paper and print the extract
  python3 -I fetch.py --write   fetch the paper and write extract/tablets.csv
  python3 -I fetch.py --check   check the extract, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "tablets.csv")
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11416170/fullTextXML"
TIMES = (15, 30, 45, 60, 75, 90, 120)
HEAD = ["tablet", "falls_apart_min"] + [f"dissolved_{t}_min_percent" for t in TIMES]


def tables(xml):
    out = []
    for t in re.findall(r"(?s)<table-wrap.*?</table-wrap>", xml):
        out.append([[html.unescape(re.sub("<[^>]+>", "", c)).strip() for c in re.findall(r"(?s)<t[dh].*?</t[dh]>", r)]
                    for r in re.findall(r"(?s)<tr.*?</tr>", t)])
    return out


def rows(xml):
    t = tables(xml)
    apart = next(r for r in t[0] if len(r) > 1 and r[1] == "Disintegration")[2:8]
    shares = {}
    for r in t[3]:
        r = r[1:] if r and r[0].startswith("Dissolution") else r
        if r and r[0].isdigit():
            shares[int(r[0])] = r[1:7]
    return [["ABCDEF"[k], float(apart[k])] + [float(shares[m][k]) for m in TIMES] for k in range(6)]


def check():
    with open(OUT, encoding="utf-8", newline="") as f:
        got = list(csv.reader(line for line in f if not line.startswith("#")))
    assert got[0] == HEAD
    table = {r[0]: [float(x) for x in r[1:]] for r in got[1:]}
    assert "".join(table) == "ABCDEF"
    for r in table.values():
        assert 0 < r[0] < 15 and all(a <= b <= 100 for a, b in zip(r[1:], r[2:])) and r[2] > 95
    assert table["B"][:3] == [9.0, 61.4, 96.7]
    print("ok: 6 tablets, each apart in less than 15 minutes and more than 95 percent dissolved after 30")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        ask = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        lines = ["# Six kinds of tablet with 500 mg of paracetamol. Marisa and others 2024, doi 10.1155/2024/9437835, Tables 1 and 4, CC BY 4.0."]
        lines += [",".join(str(x) for x in r) for r in [HEAD] + rows(urllib.request.urlopen(ask, timeout=60).read().decode("utf-8"))]
        text = "\n".join(lines) + "\n"
        if "--write" in sys.argv:
            with open(OUT, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        else:
            print(text, end="")
