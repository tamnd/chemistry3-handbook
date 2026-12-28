"""B3, Chapter 14, fig:cpr-data. Signs in Table 1 of Brokowski 2018, counted from data/B3/sixty-one-statements."""

import collections
import csv
from pathlib import Path

from _b3 import EDGE, WRONG, page
from _b3_01 import words
from chb.figlib import FULL, figure

BLUE, PALE = "#1E3A8A", "#D9DEE8"
FILE = Path(__file__).resolve().parents[2] / "data" / "B3" / "sixty-one-statements" / "extract" / "statements.csv"
NAMES = {"safety_worries": "safety is a worry", "separates_laboratory_and_use": "laboratory and use are two things", "technical_worries": "the method has technical troubles", "asks_for_public_input": "the public should be heard",
         "not_allowed_now": "it should not be allowed now", "no_enhancement_now": "no healthy trait improved now", "consent_is_difficult": "consent is difficult", "temporary_ban": "a ban for some time", "asks_for_broad_agreement": "a broad agreement in society"}


@figure("b3-14-data-statements", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Nine bars of equal length for 61 statements, each split into said, denied and not said. Said expressly: safety is a worry 57, laboratory and use are two things 55, technical troubles 51, the public should be heard 48, not allowed now 40, no improving 15, consent is difficult 13, a ban for some time 9, a broad agreement 5. Denied: 3 at not allowed now, 3 at the ban, 1 at the broad agreement.")
def statements(c):
    page(c, FULL, 2.75)
    with open(FILE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    x0, unit = 5.6, 7.6 / 61
    for k, (key, name) in enumerate(NAMES.items()):
        n = collections.Counter(r[key] for r in rows)
        y = 6.6 - 0.62 * k
        words(c, x0 - 0.2, y, name, "left")
        u = x0
        for sign, ink in (("+", BLUE), ("-", WRONG), ("0", PALE)):
            if n[sign]:
                v = u + n[sign] * unit
                c.polygon([(u, y - 0.21), (v, y - 0.21), (v, y + 0.21), (u, y + 0.21)], fill=ink, color=None)
                if sign == "+":
                    words(c, v - 0.08, y, f"{n[sign]}", "left", "white")
                elif sign == "-":
                    words(c, v + 0.08, y, f"{n[sign]} denied", "right", WRONG)
                u = v
    foot = 1.25
    c.segment((x0, foot), (x0 + 61 * unit, foot), color=EDGE, width=1.0)
    for t in (0, 10, 20, 30, 40, 50, 61):
        c.segment((x0 + t * unit, foot), (x0 + t * unit, foot - 0.1), color=EDGE, width=0.8)
        words(c, x0 + t * unit, foot - 0.12, f"{t}", "below", gap=1)
    words(c, x0 + 61 * unit, 0.4, "statements", "left")
