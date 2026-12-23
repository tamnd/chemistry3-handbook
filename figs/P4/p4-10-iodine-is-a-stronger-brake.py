"""P4, Chapter 10, fig:whl-list. Five foreign gases of 1907: the weight of the molecule and the effect on the rate."""

from _p4_10 import BACK, FULL, GREY, ROOT, frame, page, pl

from chb.figlib import figure

GASES = {"H2O": (18, 0), "air": (30, 0), "HBr": (81, 1), "CCl4": (154, 0), "I2": (254, 2)}
NAMES = {"H2O": "water vapour", "air": "air", "HBr": "hydrogen bromide", "CCl4": "carbon tetrachloride", "I2": "iodine"}
_t = pl.read_table(ROOT + "/data/P4/bodenstein-lind-1907/extract/iodine.csv")
assert min(_t["ratio"]) >= 4 and max(_t["ratio"]) <= 12


@figure("p4-10-iodine-is-a-stronger-brake", size=(FULL, 2.4), kind="graph",
        alt="Five gases that were added, by the weight of the molecule and by the effect. Water vapour with 18, air with 30 and carbon "
            "tetrachloride with 154 g/mol had no effect. Hydrogen bromide with 81 was a strong brake, and iodine with 254 a stronger one.")
def gases(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 270), (0, 2.3), (2.2, 1.0, 11.4, 5.4))
    f.axes("M", "", "g/mol", "", xticks=range(0, 251, 50), yticks=(), over=0.3)
    for y, words in ((0, "no effect"), (1, "a brake"), (2, "a strong brake")):
        q = f(0, 0.18 + y)
        c.segment(q, f(270, 0.18 + y), color="light", width=0.6)
        c.text(q, words, pos="left", gap=4, tick=True)
    for g, (m, y) in GASES.items():
        q = f(m, 0.18 + y)
        c.point(q, color=BACK if y else GREY, r=3.2)
        dy = 0.42 if g != "H2O" else 0.85
        if g == "H2O":
            c.segment(q + (0, 0.12), q + (0, 0.65), color="muted", width=0.5)
        c.text(q + (0.0 if g not in ("H2O", "I2") else (0.6 if g == "H2O" else -0.1), dy), NAMES[g], pos="center" if g != "air" else "right",
               gap=0, color=BACK if y else "ink")
