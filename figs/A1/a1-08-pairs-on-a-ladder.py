"""A1, Chapter 8, fig:rdx-ladder. Six pairs at 25 °C under standard conditions, with the large potentials at the bottom."""

from _a1_08 import GOLD_EDGE, POTENTIAL, STRUT, W, ce, electron, page

from chb.figlib import FULL, figure

H = 3.3
TOP, UNIT = 7.35, 4.35                     # cm: the height of 0 V, and the length of a volt
PAIRS = ((POTENTIAL["tetrathionate"], ce("S4O6^2-"), ce("S2O3^2-"), "thiosulfate"), (POTENTIAL["iodine"], ce("I2"), ce("I^-"), "iodine"),
         (POTENTIAL["iron"], ce("Fe^3+"), ce("Fe^2+"), "iron"), (1.229, ce("O2"), ce("H2O"), "oxygen"),
         (POTENTIAL["dichromate"], ce("Cr2O7^2-"), ce("Cr^3+"), "dichromate"), (1.512, ce("MnO4^-"), ce("Mn^2+"), "permanganate"))
assert [p[0] for p in PAIRS] == [0.08, 0.534, 0.769, 1.229, 1.36, 1.512]


def height(e):
    return TOP - UNIT * e


@figure("a1-08-pairs-on-a-ladder", size=(FULL, H), aspect="auto", kind="graph",
        alt="A ladder with the scale of volts growing downward. From top to bottom: thiosulfate 0.08, iodine 0.534, iron 0.769, oxygen 1.229, dichromate 1.36 "
            "and permanganate 1.512 volts. One electron falls from thiosulfate to iodine, and one from iodide to dichromate.")
def ladder(c):
    page(c, FULL, H)
    c.arrow((1.45, TOP + 0.15), (1.45, 0.25), width=0.9)
    for k in range(0, 9):
        y = height(0.2 * k)
        c.segment((1.38, y), (1.52, y), width=0.8)
        c.text((1.4, y), "0" if k == 0 else f"{0.2 * k:.1f}", pos="left", gap=4, tick=True)
    c.text((0.2, 8.0), STRUT + "potential, V", pos="right")
    c.text((5.1, 8.0), STRUT + "takes electrons", color="mutedtext")
    c.text((9.3, 8.0), STRUT + "gives electrons", color="mutedtext")
    for e, take, give, _name in PAIRS:
        y, strong = height(e), e == 0.534
        c.segment((6.0, y), (8.4, y), color="ink", width=2.6 if strong else 1.6)
        c.text((5.9, y), take, pos="left", gap=3)
        c.text((8.5, y), give, pos="right", gap=3)
        c.text((W - 0.3, y), STRUT + f"{e:.3f} V" if e not in (0.08, 1.36) else STRUT + f"{e:.2f} V", pos="left")
        c.segment((1.52, y), (4.3 if e != 1.36 else 3.9, y), color="light", width=0.7, layer=0)
    for a, b, x0, x1 in ((0.08, 0.534, 7.9, 6.7), (0.534, 1.36, 7.9, 6.7)):
        p, q = (x0, height(a) - 0.12), (x1, height(b) + 0.12)
        c.arrow(p, q, color=GOLD_EDGE, width=1.2, dash="dashed")
        electron(c, p[0] + 0.35 * (q[0] - p[0]), p[1] + 0.35 * (q[1] - p[1]), 0.14)
