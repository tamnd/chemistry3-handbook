"""O2, One page of Volume O1, fig:o2-one-page-of-o1. The five things from the first course, one small picture for each."""

from _o2 import CENTRE, IN, OUT, POOR, RICH, STRUT, bent, cross, hook, page, tint
from _o2_06 import panel, smooth

from chb.figlib import FULL, figure

H = 3.55
ACIDS = [("acetic acid", 4.76, 0), ("ammonium", 9.25, 0), ("phenol", 9.99, 1), ("water", 14.00, 0), ("ethanol", 15.9, 1), ("acetone", 19.3, 0)]
SHOWN = {n: f"{v:.2f}" if v < 14.5 else f"{v:.1f}" for n, v, _ in ACIDS}


def head(c, x, y, k, words):
    c.circle((x + 0.32, y - 0.34), 0.2, color=None, fill="ink")
    c.text((x + 0.32, y - 0.34), STRUT + str(k), color="white", gap=0)
    c.text((x + 0.65, y - 0.34), STRUT + words, pos="right", gap=0)


def atom(c, x, y, t, colour="ink", r=0.25):
    c.circle((x, y), r, fill="white", color=None)
    c.text((x, y), r"$\mathrm{" + t + "}$", color=colour, gap=0)


@figure("o2-00-one-page-of-o1", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five numbered pictures. 1, an arrow is a pair: a curved arrow from the pair of Nu to a carbon atom, and a second one from the bond between carbon and X to X. 2, rich meets poor: oxygen of C=O has a red minus, carbon a blue plus, and a pair comes to carbon. "
            "3, the table of acids as a ladder, from acetic acid with 4.76 at the top to acetone with 19.3 at the bottom, and an arrow down for the proton. 4, a hill between two valleys: the hill says how fast, the lower valley says how far. "
            "5, leaving groups: OH, struck out, and water, with a hook.")
def five(c):
    page(c, FULL, H)
    top, mid, low = 8.95, 4.5, 0.08
    a, b = 4.42, 8.72
    for box in ((0.05, mid, a - 0.05, top), (a + 0.05, mid, b - 0.05, top), (b + 0.05, mid, 13.41, top), (0.05, low, 6.68, mid - 0.1), (6.78, low, 13.41, mid - 0.1)):
        panel(c, *box)
    head(c, 0.05, top, 1, "an arrow is a pair")
    x, y = 0.75, 6.55
    c.segment((x + 1.5, y), (x + 2.75, y), color="ink", width=1.4)
    atom(c, x, y, "Nu", IN, 0.3)
    for s in (-0.09, 0.09):
        c.circle((x + 0.42, y + s), 0.045, color=None, fill=IN)
    atom(c, x + 1.5, y, "C", CENTRE)
    atom(c, x + 2.75, y, "X", OUT)
    bent(c, (x + 0.5, y + 0.14), (x + 1.32, y + 0.27), 0.5)
    bent(c, (x + 2.1, y + 0.1), (x + 2.72, y + 0.33), 0.45)
    c.text((2.2, 5.45), STRUT + "one pair comes,", color="mutedtext", gap=0)
    c.text((2.2, 5.0), STRUT + "one pair goes", color="mutedtext", gap=0)

    head(c, a + 0.05, top, 2, "rich meets poor")
    x, y = a + 2.55, 6.35
    c.circle((x + 0.05, y + 1.18), 0.5, color=None, fill=tint(RICH, 0.78))
    c.circle((x, y), 0.48, color=None, fill=tint(POOR, 0.78))
    for s in (-0.07, 0.07):
        c.segment((x + s, y), (x + s, y + 1.2), color="ink", width=1.4)
    for s in (-1, 1):
        c.segment((x, y), (x + s * 0.72, y - 0.42), color="ink", width=1.4)
    c.circle((x, y), 0.22, color=None, fill=tint(POOR, 0.78))
    c.text((x, y), "$\\mathrm{C}$", gap=0)
    c.circle((x, y + 1.2), 0.24, color=None, fill=tint(RICH, 0.78))
    c.text((x, y + 1.2), "$\\mathrm{O}$", gap=0)
    c.text((x + 0.75, y + 1.25), "$\\delta-$", color=RICH, gap=0)
    c.text((x + 0.75, y + 0.12), "$\\delta+$", color=POOR, gap=0)
    for s in (-0.09, 0.09):
        c.circle((x - 1.65, y + 0.25 + s), 0.045, color=None, fill=IN)
    c.path([(x - 1.5, y + 0.23), (x - 0.55, y + 0.06)], color="accent", width=1.0, arrow="->")
    c.text((a + 2.15, 5.0), STRUT + "a pair goes to carbon", color="mutedtext", gap=0)

    head(c, b + 0.05, top, 3, "the table of acids")
    at = lambda v: 8.05 - (v - 4.76) * (8.05 - 4.85) / (19.3 - 4.76)
    line = b + 2.62
    c.segment((line, at(4.0)), (line, at(20.0)), color="muted", width=1.0)
    for name, v, side in ACIDS:
        y = at(v)
        s = 1 if side else -1
        c.segment((line, y), (line + s * 0.12, y), color="ink", width=1.0)
        c.text((line + s * 0.2, y), STRUT + (f"{name} {SHOWN[name]}" if s < 0 else f"{SHOWN[name]} {name}"), pos="right" if side else "left", gap=0)
    c.arrow((line + 0.6, at(4.9)), (line + 0.6, at(8.6)), color=POOR, width=1.4)
    c.text((line + 0.8, (at(4.9) + at(8.6)) / 2), "$\\mathrm{H^{+}}$", pos="right", color=POOR, gap=0)

    head(c, 0.05, mid - 0.1, 4, "the hill and the two valleys")
    way = smooth([(0.9, 1.55), (2.75, 3.25), (4.9, 0.6)])
    c.path([(0.45, 1.55), *way, (5.4, 0.6)], color="ink", width=1.6)
    c.segment((0.9, 1.55), (5.95, 1.55), color="muted", width=0.7, dash="dashed")
    c.arrow((1.05, 1.6), (1.05, 3.22), color=OUT, width=1.2, both=True)
    c.text((0.3, 3.5), STRUT + "how fast", pos="right", color=OUT, gap=0)
    c.segment((0.95, 3.25), (2.75, 3.25), color="muted", width=0.7, dash="dashed")
    c.arrow((5.2, 0.66), (5.2, 1.5), color=IN, width=1.2, both=True)
    c.text((5.35, 1.08), STRUT + "how far", pos="right", color=IN, gap=0)
    

    head(c, 6.78, mid - 0.1, 5, "the leaving group")
    for x, t, ion, words, ok in ((7.6, "OH", "HO^{-}", "a strong base", False), (10.95, r"OH_2^{+}", r"H_2O", "a weak base", True)):
        c.segment((x, 2.95), (x + 1.15, 2.95), color="ink", width=1.4)
        atom(c, x, 2.95, "C", CENTRE)
        c.circle((x + 1.1, 2.95), 0.27, color=None, fill="white")
        c.text((x + 0.95, 2.95), r"$\mathrm{" + t + "}$", pos="right", color=OUT, gap=0)
        c.arrow((x + 0.55, 2.55), (x + 0.55, 1.9), color="muted" if ok else "light", width=1.2)
        c.text((x + 0.55, 1.55), r"$\mathrm{" + ion + "}$", color=OUT, gap=0)
        c.text((x + 0.55, 1.02), STRUT + words, color="mutedtext", gap=0)
        (hook if ok else cross)(c, x + 1.15, 2.25)
