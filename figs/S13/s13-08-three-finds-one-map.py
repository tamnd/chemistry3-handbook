"""S13, Chapter 8, fig:men-three-finds-one-map. The three finds on a line of the years, from data/S13/mendeleev-1871."""

import csv
from pathlib import Path

from _s13 import page
from _s13_cards import card

from chb.figlib import FULL, figure, tint

DATA = Path(__file__).resolve().parents[2] / "data/S13/mendeleev-1871/extract"
with open(DATA / "finds.csv", encoding="utf-8", newline="") as _f:
    FINDS = {r["symbol"]: int(r["year"]) for r in csv.DictReader(_f)}
with open(DATA / "forecasts.csv", encoding="utf-8", newline="") as _f:
    TOLD = {r["symbol"]: r["forecast"] for r in csv.DictReader(_f) if r["property"] == "atomic weight"}
TODAY = {"Ga": f"{card('Ga').mass:.2f}", "Sc": "44.96", "Ge": f"{card('Ge').mass:.2f}"}
assert FINDS == {"Ga": 1875, "Sc": 1879, "Ge": 1886} and TOLD == {"Ga": "69", "Sc": "44", "Ge": "72"}


def at(year):
    return 0.9 + 0.68 * (year - 1870)


@figure("s13-08-three-finds-one-map", size=(FULL, 2.4), kind="map",
        alt="A line of the years from 1870 to 1887. In 1871 stands the forecast of three elements. In 1875 gallium was found, foretold with the "
            "mass 69 and today 69.72. In 1879 scandium, foretold with 44 and today 44.96. In 1886 germanium, foretold with 72 and today "
            "72.63.")
def finds(c):
    page(c, FULL, 2.4)
    c.arrow((0.4, 1.1), (13.3, 1.1), color="ink", width=1.0)
    for y in (1870, 1875, 1880, 1885):
        c.segment((at(y), 1.0), (at(y), 1.2), color="ink", width=0.8)
        c.label((at(y), 0.55), str(y), pos="center", size="footnotesize", tick=True)
    c.circle((at(1871), 1.1), 0.11, color="#BE123C", fill="#BE123C", width=0.8)
    c.segment((at(1871), 1.25), (at(1871), 4.1), color="#BE123C", width=0.8)
    c.text((at(1871) - 0.3, 5.1), "1871", pos="right", gap=0, color="#BE123C")
    c.text((at(1871) - 0.3, 4.6), "three forecasts", pos="right", gap=0, color="#BE123C", size="footnotesize")
    for s, name in (("Ga", "gallium"), ("Sc", "scandium"), ("Ge", "germanium")):
        x = at(FINDS[s])
        c.circle((x, 1.1), 0.11, color="#0F6868", fill="#0F6868", width=0.8)
        c.segment((x, 1.25), (x, 1.8), color="#0F6868", width=0.8)
        c.rounded_rect(x - 1.31, 1.8, x + 1.31, 4.1, 0.1, color="#0F6868", width=1.0, fill=tint("#0F6868", 0.92))
        c.text((x, 3.7), rf"\textbf{{{name}}}")
        c.text((x, 3.15), f"found {FINDS[s]}", size="footnotesize")
        c.text((x, 2.65), f"foretold {TOLD[s]}", size="footnotesize")
        c.text((x, 2.15), f"today {TODAY[s]}", size="footnotesize")
        c.path([(at(1871), 4.1), (at(1871), 4.35), (x, 4.35), (x, 4.15)], color="#BE123C", width=0.7, dash="dashed", arrow="->")
