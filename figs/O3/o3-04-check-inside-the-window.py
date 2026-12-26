"""O3, Chapter 4, fig:sup-check-window. Two windows and five acids without names."""

from _o3_04 import GREY, page, ruler, tint, words

from chb.figlib import FULL, figure

H = 2.0
LIQUIDS = (("liquid 1", 2, 16), ("liquid 2", 10, 30))
ACIDS = {"A": -4, "B": -1, "C": 5, "D": 13, "E": 24}


@figure("o3-04-check-inside-the-window", size=(FULL, H), kind="graph",
        alt="A ruler of pKa from -8 to 32 with five acids: A at -4, B at -1, C at 5, D at 13 and E at 24. Liquid 1 has its walls at 2 and 16. Liquid 2 has its walls "
            "at 10 and 30.")
def check(c):
    page(c, FULL, H)
    at = ruler(c, 0.6, 12.8, 1.25, -8, 32, 4)
    for letter, v in ACIDS.items():
        c.circle((at(v), 1.62), 0.24, fill="white", color="ink", width=1.0)
        words(c, at(v), 1.62, letter)
        c.segment((at(v), 1.25), (at(v), 1.38), color="ink", width=1.0)
        c.segment((at(v), 1.86), (at(v), 4.55), color=tint(GREY, 0.4), width=0.6, dash="dashed")
    for (name, a, b), y in zip(LIQUIDS, (3.85, 2.75), strict=True):
        c.polygon([(at(a), y - 0.32), (at(b), y - 0.32), (at(b), y + 0.32), (at(a), y + 0.32)], fill=tint(GREY, 0.82), color=GREY, width=0.8)
        for v in (a, b):
            c.segment((at(v), y - 0.4), (at(v), y + 0.4), color="ink", width=1.6)
        words(c, at({"liquid 1": 9, "liquid 2": 18.5}[name]), y, name)
