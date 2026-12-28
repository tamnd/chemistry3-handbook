"""B3, Chapter 7, fig:rnp-three-messages. INS-201, 202 and 203 of Ensembl to scale, from data/B3/messages-of-insulin. The places count along the longest stretch, 12 letters before the first letter of our gene; the text goes from 251 to 1370."""

import csv
from pathlib import Path

from _b3 import GREY, PROTEIN, page, tint
from _b3_01 import words
from _b3_numbers import START, STOP
from chb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data" / "B3" / "messages-of-insulin" / "extract" / "messages.csv"


@figure("b3-07-three-messages-one-gene", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three messages along the same line. INS-201 and INS-202 have three boxes each with two thin lines between them, and the first box of INS-201 is longer. INS-203 has two boxes, for its first one goes on through intron 1. The dark part is the same in all three.")
def three_messages_one_gene(c):
    page(c, FULL, 2.3)
    with open(DATA, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["message"] in ("INS-201", "INS-202", "INS-203")]
    first, last, x, w, n = START + 12, STOP + 12, 1.75, 9.6, 1443
    def at(a):
        return x + w * a / n
    words(c, 13.4, 5.35, "letters", "left", "mutedtext")
    for k, r in enumerate(rows):
        y, dark = 4.55 - 1.3 * k, 0
        parts = [tuple(map(int, e.split("-"))) for e in r["exons"].split()]
        if sum(b - a + 1 for a, b in parts) != int(r["letters"]):
            raise ValueError("a length does not agree")
        c.segment((at(parts[0][0]), y), (at(parts[-1][1]), y), color=GREY, width=1.6)
        for a, b in parts:
            c.polygon([(at(a - 1), y - 0.27), (at(b), y - 0.27), (at(b), y + 0.27), (at(a - 1), y + 0.27)], fill=tint(PROTEIN, 0.75), color=PROTEIN, width=0.9)
            s, t = max(a, first), min(b, last)
            if s < t:
                dark += t - s + 1
                c.polygon([(at(s - 1), y - 0.27), (at(t), y - 0.27), (at(t), y + 0.27), (at(s - 1), y + 0.27)], fill=PROTEIN, color=PROTEIN, width=0.9)
        if dark != 333:
            raise ValueError("the text for the protein has 333 letters")
        words(c, 0.1, y, r["message"], "right")
        words(c, 13.4, y, r["letters"], "left")
    c.segment((at(0), 0.85), (at(200), 0.85), width=1.2)
    words(c, at(200) + 0.15, 0.85, "200 letters", "right")
