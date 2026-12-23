"""Q1, Chapter 2, fig:box-gap-against-length. The energy of the photon against the length: measured dots, and the law of the box."""

from _q1_02 import BOX, DYES, HC, INK, MOST, POTENTIAL, frame, page, text, tint

from chb.figlib import figure

H = 2.7
GAPS = [HC / w for _, w in DYES]
assert [round(g, 2) for g in GAPS] == [2.93, 2.23, 1.91, 1.64]


def gap(length):
    """The smallest jump in a box of this length (nm) whose electrons are as many as its bonds."""
    return BOX * (length / 0.139 + 1) / length ** 2


@figure("q1-02-gap-against-length", size=(MOST, H), kind="graph",
        alt="Photon energy in electronvolts against the length of the chain from 0.7 to 1.8 nanometres. The computed curve falls from 3.78 at the first dye to 1.76 at the last. The four measured dots at 2.93, 2.23, 1.91 and "
            "1.64 lie below it.")
def against(c):
    page(c, MOST, H)
    f = frame(c, (0.7, 1.8), (0, 5), (1.2, 1.0, 10.4, 6.0))
    f.axes("L", r"\mathrm{energy\ of\ the\ photon}", r"\mathrm{nm}", r"\mathrm{eV}", xticks=(0.8, 1.0, 1.2, 1.4, 1.6, 1.8), yticks=(0, 1, 2, 3, 4, 5), over=0.3)
    f.curve(gap, 0.71, 1.8, color=POTENTIAL, width=2.0)
    for (n, _), g in zip(DYES, GAPS):
        x = n * 0.139
        c.segment(f(x, g), f(x, gap(x)), color=tint(INK, 0.4), width=0.8, dash="dotted")
        c.point(f(x, g), color=INK, r=2.6)
        text(c, *f(x, g), str(n), INK, "below", gap=4)
    text(c, *f(1.02, 3.55), "the box, computed", POTENTIAL, "right", gap=4)
    text(c, *f(1.24, 0.85), "measured; the number counts the electrons", INK, "center")
