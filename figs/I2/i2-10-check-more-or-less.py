"""I2, Chapter 10, fig:stb-check-totals, for @chk:stb-more-or-less. Four solutions of nickel(II) with ammonia and a claim about each."""
from _i2 import STRUT, page

from chb.figlib import FULL, figure

H = 2.1
ROWS = (("A", "0.0010", "0.10", "nearly all ammonia stays free"), ("B", "0.10", "0.10", "each ion has one ammonia"),
        ("C", "0.010", "0.060", "each has six, and nothing is free"), ("D", "0.010", "0.030", "the mean number is below three"))


@figure("i2-10-check-more-or-less", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with four lines. A: nickel 0.0010, ammonia 0.10, claim: nearly all ammonia stays free. B: 0.10 and 0.10, each ion has one "
            "ammonia. C: 0.010 and 0.060, each has six, and nothing is free. D: 0.010 and 0.030, the mean number is below three.")
def claims(c):
    page(c, FULL, H)
    c.rounded_rect(0.2, 0.2, 13.2, 5.1, 0.12, color="#475569", width=1.1, fill="white")
    for x, t in ((1.3, "nickel"), (3.6, "ammonia"), (6.2, "claim")):
        c.text((x, 4.62), STRUT + t, pos="right", gap=0, color="mutedtext")
    for k, (name, metal, ligand, words) in enumerate(ROWS):
        y = 3.72 - 0.98 * k
        c.segment((0.2, y + 0.49), (13.2, y + 0.49), color="light", width=0.8)
        c.label((0.7, y), rf"\mathbf{{{name}}}", pos="center", gap=0)
        c.label((1.3, y), metal, pos="right", gap=0)
        c.label((3.6, y), ligand, pos="right", gap=0)
        c.text((6.2, y), STRUT + words, pos="right", gap=0)
    c.text((13.0, 4.62), STRUT + "amounts in mol/L", pos="left", gap=0, color="mutedtext")
