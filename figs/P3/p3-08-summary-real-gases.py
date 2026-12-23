"""P3, Chapter 8, fig:fug-summary. A map of the chapter: from a measured volume to the chemical potential, with three tools."""

from _p3_08 import GIBBS, GREY, HEAT, MATTER, WORK, page, words
from _p3_ideas import box, link

from chb.figlib import FULL, figure


@figure("p3-08-summary-real-gases", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A map of ideas. Three boxes stand above: an equation of state with a loop, the coefficient B of the pairs, and one map in critical units. All three give the volume at each pressure or phi. "
            "The volume leads by an area to phi, phi to f = phi x p, and f to the chemical potential.")
def chart(c):
    page(c, FULL, 3.0)
    tools = (box(c, 2.35, 6.7, 4.3, 1.45, ["an equation with a loop", "equal areas give", "the pressure of boiling"], WORK, line=0.4),
             box(c, 6.85, 6.7, 4.1, 1.45, ["the first slope $B$", "pull in the cold,", "size in the heat"], MATTER, line=0.4),
             box(c, 11.25, 6.7, 4.1, 1.45, ["one map for all gases", r"$T/T_\mathrm{c}$ and $p/p_\mathrm{c}$", r"and a third number $\omega$"], HEAT, line=0.4))
    v = box(c, 2.35, 3.7, 4.1, 1.05, [r"$V_\mathrm{m}$ at each $p$", "measured or computed"], GREY, True)
    ph = box(c, 10.0, 3.7, 4.3, 1.05, [r"$\ln\phi = \int_0^p \frac{1}{p'}\left(\frac{p'V_\mathrm{m}}{RT} - 1\right)\mathrm{d}p'$"], GREY, True)
    f = box(c, 2.35, 1.1, 4.1, 1.05, [r"$f = \phi\,p$", r"in a crowd $f_i = \phi_i\,x_i\,p$"], GREY, True)
    m = box(c, 10.0, 1.1, 4.3, 1.05, [r"$\mu = \mu^\circ + RT\ln(f/p^\circ)$"], GIBBS, True)
    link(c, tools[0], v)
    link(c, tools[1], ph)
    link(c, tools[2], ph)
    link(c, v, ph, "take the area")
    link(c, ph, f)
    link(c, f, m, "put it in")
