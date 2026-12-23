"""Q1, Chapter 2, fig:box-problem-two-chains. Measured photon energies of the polyenes and of the four dyes against one over the number of bonds (data/Q1/cyanine-dyes)."""

from _q1_02 import DYES, HC, INK, KINETIC, MOST, PLUS, frame, page, read, text

from chb.figlib import figure

H = 2.9
CHAINS = [(int(r["double_bonds"]), float(r["wavelength_angstrom"]) / 10) for r in read("polyenes")]
assert [q for q, _ in CHAINS] == [2, 3, 4, 5, 6, 11, 12, 15]


@figure("q1-02-problem-two-chains", size=(MOST, H), kind="graph",
        alt="Photon energy in electronvolts against one over the number of bonds, 0 to 0.22. Eight filled dots for chains with alternating bonds fall from 5.7 at 0.2 to 2.5 at 0.03, and they do not go to zero. Four squares for the "
            "dyes fall from 2.9 at 0.17 to 1.6 at 0.08 and point near to zero.")
def chains(c):
    page(c, MOST, H)
    f = frame(c, (0, 0.22), (0, 6), (1.0, 1.0, 10.6, 6.0))
    f.axes("", r"\mathrm{energy\ of\ the\ photon}", "", r"\mathrm{eV}", xticks=(0, 0.05, 0.1, 0.15, 0.2), yticks=(0, 1, 2, 3, 4, 5, 6), over=0.3)
    text(c, 5.8, 0.28, "1 divided by the number of bonds", INK)
    for q, w in CHAINS:
        c.point(f(1 / (2 * q + 1), HC / w), color=PLUS, r=2.8)
    for n, w in DYES:
        p = f(1 / n, HC / w)
        c.polygon([(p[0] + a * 0.1, p[1] + b * 0.1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], color=KINETIC, fill=KINETIC, width=1.0)
    text(c, *f(0.105, 4.6), "bonds alternate", PLUS, "left", gap=3)
    text(c, *f(0.135, 1.6), "the four dyes", KINETIC, "right", gap=3)
