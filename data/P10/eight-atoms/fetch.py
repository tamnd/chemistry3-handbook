#!/usr/bin/env python3
"""The eight atoms of flerovium in a channel with gold: Table 1 of Yakushev and others (2022), without the lines on how the atoms were made.

usage:
  python3 -I fetch.py --download FOLDER   get the article from the open archive Europe PMC, after a look at its robots.txt
  python3 -I fetch.py --write FOLDER      make extract/events.csv from it
  python3 -I fetch.py --check FOLDER      make it again and compare; without FOLDER it compares only the check sum

The paper counts the counters of each half of the channel from 1 to 32. We count them in one line from 1 to 64.
"""

import csv
import hashlib
import io
import os
import re
import sys
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9453156/fullTextXML"
HEAD = ("event", "run", "mass_number", "counter", "temperature_C", "wall", "alpha_MeV", "next_step_s", "next_step", "second_step_s", "chance_of_accident",
        "daughter_counter", "daughter_temperature_C")


def download(folder):
    robots = urllib.robotparser.RobotFileParser("https://www.ebi.ac.uk/robots.txt")
    robots.read()
    if not robots.can_fetch("*", URL):
        sys.exit("robots.txt does not allow this address")
    with urllib.request.urlopen(URL, timeout=120) as r, open(os.path.join(folder, "article.xml"), "wb") as f:
        f.write(r.read())


def cells(row):
    return [re.sub(r"\s+", "", re.sub("<[^>]+>", "", x)).replace("−", "-").replace("\u2013", "-") for x in re.findall(r"<td.*?</td>", row, re.DOTALL)]


def places(text):
    """The counters and temperatures in a cell such as I-13(a1)/21°CI-31(a2,SF)/21°C."""
    return [(int(n) + (32 if half == "II" else 0), int(t)) for half, n, t in re.findall(r"(II?)-(\d+)(?:\([^)]*\))?/(-?\d+)°C", text)]


def table(folder):
    with open(os.path.join(folder, "article.xml"), encoding="utf-8") as f:
        text = f.read()
    text = text[text.index('id="T1"'):]
    rows = [cells(r) for r in re.findall(r"<tr.*?</tr>", text[text.index("<tbody"):text.index("</tbody>")], re.DOTALL)]
    events, run = [], ""
    for r in rows:
        if r[0].startswith("Run"):
            run = r[0][3:]
        elif r[0].startswith("Incomplete"):
            break
        elif r[0].isdigit():
            letters = r[1]
            at = places(r[5])
            chance = re.fullmatch(r"([\d.]+)⋅10(-\d+)", r[4])
            events.append([int(r[0]), run, int(re.search(r"/(\d+)Fl", letters)[1]), *at[0], {"Au": "gold", "Ice": "ice"}[r[6]], re.search(r"α1\(([\d.]+)\)", letters)[1],
                           r[2], "alpha" if "α2" in letters else "split", "" if r[3] == "-" else r[3], f"{chance[1]}e{chance[2]}", *(at[1] if len(at) > 1 else at[0])])
        elif places(r[0]):
            events[-1][-2:] = places(r[0])[0]                 # event 6 has the place of its daughter in a line of its own
    if [e[0] for e in events] != list(range(1, 9)):
        sys.exit("the table has another form than expected")
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([HEAD, *events])
    return out.getvalue()


def main():
    way, path = (sys.argv[1:] + ["", ""])[:2]
    target = os.path.join(HERE, "extract", "events.csv")
    if way == "--download":
        download(path)
    elif way == "--write":
        with open(target, "w", encoding="utf-8") as f:
            f.write(table(path))
        with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
            for name in ("fetch.py", "extract/events.csv"):
                with open(os.path.join(HERE, name), "rb") as g:
                    f.write(f"{hashlib.sha256(g.read()).hexdigest()}  {name}\n")
    elif way == "--check":
        with open(target, encoding="utf-8") as f:
            now = f.read()
        with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
            good = hashlib.sha256(now.encode()).hexdigest() + "  extract/events.csv" in f.read()
        good = good and (not path or table(path) == now)
        print("the same" if good else "DIFFERENT")
        sys.exit(0 if good else 1)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
