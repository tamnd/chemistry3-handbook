"""The big sheet of O2: the 24 reactions of _o2_numbers.DOZENS as formulas of start, partner and product, for the figures of
Chapter 8 and for the sheet to print at the front of the volume.

    sheet(c, words=True)             # the whole sheet, with the words or with an empty box in their place
    tell(c, 21, right, y)            # the word of place 21
    cage(c, x, y, k)                 # the number of place k in a circle
    ce("RCH(OH)OR'")                 # a formula; a digit is an index, a sign at the end is the charge

R stands for a group of carbon atoms, M for a metal and X for a halogen. Water and other small products are not written.
"""

import re

from _o2 import both, move, tint
from _o2_01 import say
from _o2_numbers import DOZENS

INK = {"A": "#1D4ED8", "L": "#B45309", "H": "#86198F", "E": "#4D7C0F"}
WORDS = {k + 1: row[2] for k, row in enumerate(DOZENS)}

# place: (start, partner, product)
LINES = {
    1: ("RCHO", "H2O", "RCH(OH)2"), 2: ("RCHO", "R'OH", "RCH(OH)OR'"), 3: ("RCH(OH)OR'", "R'OH", "RCH(OR')2"),
    4: ("RCH(OR')2", "H2O", "RCHO"), 5: ("RCHO", "R'NH2", "RCH=NR'"), 6: ("RCH2COR", "R'2NH", "RCH=CR-NR'2"),
    7: ("RCH=NR'", "H2O", "RCHO"), 8: ("R2CO", "H^-", "R2CH-OH"),
    9: ("RCHO", "R'-M", "RR'CH-OH"), 10: ("RCO2R'", "2|R\"-M", "RR\"2C-OH"), 11: ("RCHO", "Ph3P=CHR'", "RCH=CHR'"),
    12: ("(RCO)2O", "R'OH", "RCO2R'"), 13: ("RCO2H", "R'OH", "RCO2R'"), 14: ("RCO2R'", "HO^-", "RCO2^-"),
    15: ("RCO2R'", "R\"NH2", "RCO-NHR\""), 16: ("RCO-NHR'", "H2O", "RCO2H"),
    17: ("RCH2-CO-R", "", "RCH=C(OH)R"), 18: ("RCO-CH3", "~base, R'-X", "RCO-CH2R'"),
    19: ("2|RCH2CHO", "~base", "RCH2CH(OH)CHRCHO"), 20: ("RCH2CH(OH)CHRCHO", "~base", "RCH2CH=CR-CHO"),
    21: ("2|RCH2-CO2R'", "~base", "RCH2CO-CHR-CO2R'"), 22: ("RCO-SR'", "^-O2C-CH2-CO-SR'", "RCO-CH2-CO-SR'"),
    23: ("R'SH", "H2C=CH-CO-R", "R'S-CH2-CH2-CO-R"), 24: ("CH2(CO2R')2", "~base, H2C=CHCOR", "(R'O2C)2CHCH2CH2COR")}


def ce(text):
    """A formula in upright letters. "~words, " in front are words, "2|" is a factor, ^- is a charge."""
    front = ""
    if text.startswith("~"):
        front, _, text = text[1:].partition(", ")
        front += ", " if text else ""
        if not text:
            return front
    if text.startswith("2|"):
        front, text = "2~", text[2:]
    out = re.sub(r"\^([+-])", lambda m: "<" + {"+": "P", "-": "N"}[m[1]] + ">", text)
    out = out.replace('"', "''")
    out = re.sub(r"('*)(\d+)", lambda m: m[1] + "_{" + m[2] + "}", out)
    out = out.replace("=", "{=}").replace("-", "{-}").replace("<N>", "^{-}").replace("<P>", "^{+}")
    return front + r"$\mathrm{" + out + "}$"


def cage(c, x, y, k, fill="white", ink="ink"):
    c.circle((x, y), 0.23, color=ink, width=0.8, fill=fill)
    say(c, x, y, str(k), "white" if fill == "ink" else "ink")


def arrow(c, x, y, length=0.42, balance=False):
    if balance:
        both(c, (x, y), length)
    else:
        c.segment((x, y), (x + length, y), color="ink", width=0.9, arrow="->")


def tell(c, k, right, y, r=0.165):
    """The word of place k with its right end at x = right. A letter with a star gets room for the star. k can be a word too."""
    x = right
    for m in reversed(WORDS.get(k, k).split()):
        x -= r + (0.8 * r if m[1:] else 0)
        move(c, m, x, y, r)
        x -= 1.3 * r


COLUMNS = ((0.0, 4.05), (4.05, 7.95), (7.95, 13.46))
ROW = 1.13


def sheet(c, words, top=9.1):
    for col, (x0, x1) in enumerate(COLUMNS):
        for row in range(8):
            k = 8 * col + row + 1
            start, partner, product = LINES[k]
            y1 = top - ROW * row
            y0 = y1 - ROW
            c.rounded_rect(x0 + 0.04, y0 + 0.04, x1 - 0.04, y1 - 0.04, 0.08, color="muted", width=0.6, fill="white")
            cage(c, x0 + 0.33, y1 - 0.33, k)
            up, down = y1 - 0.33, y0 + 0.32
            say(c, x0 + 0.65, up, ce(start) + (" + " + ce(partner) if partner else ""), "ink", "right")
            arrow(c, x0 + 0.15, down, balance=k == 17)
            say(c, x0 + 0.68, down, ce(product), "ink", "right")
            if words:
                tell(c, k, x1 - 0.13, down)
            else:
                c.rounded_rect(x1 - 0.85, down - 0.2, x1 - 0.12, down + 0.2, 0.05, color="muted", width=0.8, fill=tint("#E3C440", 0.85))
