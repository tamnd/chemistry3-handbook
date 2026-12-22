"""P1, Chapter 14, fig:sti-halogens-line. Boiling points against the number of electrons, for two families without a dipole."""

from _p1_14 import HALOGENS, HOT, NOBLE, PULL

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-14-halogens-line", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph of the boiling point in kelvin against the number of electrons in one particle. The noble gases rise "
            "from helium at 4 K to radon at 211 K. The halogens rise more steeply from fluorine at 85 K, beside argon, over "
            "chlorine at 239 and bromine at 332 to iodine at 456 K.")
def halogens_line(c):
    f = ph.Frame(c, (-6, 118), (0, 500))
    f.axes(r"\mathrm{electrons}", r"T_\mathrm{b}", "", r"\mathrm{K}", xticks=range(0, 101, 20), yticks=range(0, 401, 100), grid=False)
    c.path([f(-6, 293.15), f(114, 293.15)], color="muted", width=0.7, dash="dashed")
    c.text(f(114, 293.15), "20 °C", pos="above left", color="muted", size="footnotesize")
    for pts, colour, names, where in (
            (NOBLE, PULL, ("He", "Ne", "Ar", "Kr", "Xe", "Rn"), ("above", "above", "below right", "below right", "below right", "below right")),
            (HALOGENS, HOT, (r"\mathrm{F_2}", r"\mathrm{Cl_2}", r"\mathrm{Br_2}", r"\mathrm{I_2}"), ("above left", "above left", "above left", "above left"))):
        c.path([f(*p) for p in pts], color=colour, width=1.0)
        for (n, t), name, pos in zip(pts, names, where, strict=True):
            f.point(n, t, color=colour, hollow=colour == HOT)
            c.label(f(n, t), name if "_" in name else rf"\mathrm{{{name}}}", pos=pos, color=colour, gap=3)
    c.text(f(100, 420), "halogens", pos="below right", color=HOT, gap=5)
    c.text(f(70, 188), "noble gases", pos="above", color=PULL, gap=6)
