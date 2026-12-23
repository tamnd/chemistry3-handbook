"""S14, Chapter 5, fig:une-school-rule. Fifteen substances on the ruler of the school rule: circle, square and triangle for what they are."""

from _s14_05 import CHI, MARK, page, ruler, words
from chb.figlib import FULL, figure

# name, the two elements, kind (m metal, i ions, s shared pairs), height, side of the word
ALL = [("Cl_2", "Cl", "Cl", "s", 1, "right"), ("", "C", "C", "s", 4, "right"), ("Al", "Al", "Al", "m", 2, "right"), ("Cu", "Cu", "Cu", "m", 3, "right"),
       ("CH_4", "H", "C", "s", 1, "above"), ("CCl_4", "C", "Cl", "s", 2, "above"), ("NH_3", "H", "N", "s", 1, "above"), ("HCl", "H", "Cl", "s", 3, "above"),
       ("H_2O", "H", "O", "s", 1, "above"), ("SiO_2", "Si", "O", "s", 2, "above"), ("HF", "H", "F", "s", 1, "above"), ("SiF_4", "Si", "F", "s", 3, "left"),
       ("MgO", "Mg", "O", "i", 2, "left"), ("NaCl", "Na", "Cl", "i", 1, "right"), ("NaF", "Na", "F", "i", 1, "above")]
INK = {"s": MARK, "i": "#B45309", "m": "#4B5563"}


def says(d):
    return "s" if d < 1.7 else "i"


GAP = {n or "diamond": round(abs(CHI[a] - CHI[b]), 2) for n, a, b, *_ in ALL}
assert sorted(GAP.values()) == [0, 0, 0, 0, 0.35, 0.61, 0.84, 0.96, 1.24, 1.54, 1.78, 2.08, 2.13, 2.23, 3.05]
assert [n for n, a, b, k, *_ in ALL if says(abs(CHI[a] - CHI[b])) != k] == ["Al", "Cu", "HF", "SiF_4"]


def mark(c, x, y, kind, r=0.17):
    """A circle for shared pairs, a square for ions, a triangle for a metal."""
    if kind == "s":
        c.circle((x, y), r, fill=INK[kind], color="white", width=0.6)
    elif kind == "i":
        c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, fill=INK[kind], color="white", width=0.6)
    else:
        c.path([(x - 1.15 * r, y - r), (x + 1.15 * r, y - r), (x, y + 1.15 * r)], closed=True, fill=INK[kind], color="white", width=0.6)


@figure("s14-05-school-rule", size=(FULL, 2.45), kind="drawing",
        alt="A ruler for the difference from 0 to 3.5 in three parts: equal below 0.4, shared and polar up to 1.7, ionic above. Over it stand 15 "
            "substances. At zero are two circles and two triangles, the metals aluminium and copper. In the part for ions stand three squares, MgO, NaCl and NaF, and two "
            "circles, HF and SiF4.")
def fifteen(c):
    page(c, FULL, 2.45)
    at = ruler(c, 0.7, 13.0, 1.55)
    words(c, (6.85, 0.65), "difference of the electronegativities", size="footnotesize")
    for name, a, b, _, level, side in ALL:
        x, y = at(abs(CHI[a] - CHI[b])), 1.75 + 0.78 * level
        c.segment((x, 2.1), (x, y), color="muted", width=0.5)
        if name:
            c.label((x, y), rf"\mathrm{{{name}}}", pos=side, size="footnotesize", gap=6)
        else:
            words(c, (x + 0.16, y), "diamond", size="footnotesize", pos=side)
    for _, a, b, kind, level, _ in ALL:
        mark(c, at(abs(CHI[a] - CHI[b])), 1.75 + 0.78 * level, kind)
    for x, kind, t in ((3.6, "s", "shared pairs"), (6.9, "i", "salt"), (8.9, "m", "metal")):
        mark(c, x, 5.8, kind)
        words(c, (x + 0.2, 5.8), t, size="footnotesize", pos="right")
