"""Check the twelve half reactions, and with a folder also fetch the two pages of Wikipedia that eleven of them come from.

    python3 -I fetch.py --check    check the rows, without the network
    python3 -I fetch.py FOLDER     the same, and get the pages into FOLDER

The numbers were typed from the pages, so this program does not write them.
"""

import csv
import hashlib
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGES = ("Table_of_standard_reduction_potentials_for_half-reactions_important_in_biochemistry", "Cytochrome_c")
F, NERNST = 96.485, 0.05916                      # kJ/(V mol), and volts for a factor of ten at 25 °C and one electron


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    for line in (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        want, name = line.split(maxsplit=1)
        if "/" not in name:      # a page as it was on the day of the reading, not kept here
            continue
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == want, name
    text = (HERE / "extract/pairs.csv").read_text(encoding="utf-8")
    assert text == (HERE / "typed-again/pairs.csv").read_text(encoding="utf-8"), "the two typings differ"
    rows = {r["pair"]: r for r in csv.DictReader(text.splitlines())}
    value = {k: float(r["E_pH7_V"]) for k, r in rows.items()}
    assert len(rows) == 12
    # two rows follow from chemistry alone: hydrogen at pH 7 is 0 - 7 x 0.0592, and oxygen is 1.229 - 7 x 0.0592
    assert abs(value["H+ / H2"] + 7 * NERNST) < 0.006 and abs(value["O2 / H2O"] - (1.229 - 7 * NERNST)) < 0.006
    # two electrons at a time: O2 to H2O2 and H2O2 to H2O have the mean of O2 to H2O
    second = 2 * value["O2 / H2O"] - value["O2 / H2O2"]
    print(f"H2O2 / H2O follows: {second:.2f} V")
    assert abs(2 * F * (value["O2 / H2O"] - value["NAD+ / NADH"]) - 220.0) < 0.05
    print(f"{len(rows)} pairs, all checks passed")
    if args[0] != "--check":
        for page in PAGES:
            request = urllib.request.Request("https://en.wikipedia.org/wiki/" + page, headers={"User-Agent": "textbook-check/1.0"})
            with urllib.request.urlopen(request, timeout=60) as r:
                (Path(args[0]) / f"{page}.html").write_bytes(r.read())
            print("fetched", page)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
