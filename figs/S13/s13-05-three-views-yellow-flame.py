"""S13, Chapter 5, fig:fla-three-views-yellow-flame. The yellow flame three times: the eye, the atoms, the numbers."""

from _s13 import electron
from _s13_05 import FLAME, INK, burner, flame, packet, ripple

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

YELLOW = "#B45309"


@figure("s13-05-three-views-yellow-flame", size=(FULL, 2.45), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What you see: a burner with a yellow flame. What the particles do: atoms of sodium in the hot gas; in one of them an electron drops from an upper to a lower step, and a yellow packet leaves. "
            "What the symbols say: the wavelength is 589 nanometres, the energy is 1240 divided by 589, which is 2.11 electronvolts.")
def views(cs):
    see, do, says = ch.three_views(*cs)
    burner(see, 5.0, 3.0, h=1.7, w=1.0)
    flame(see, 5.0, 3.0, 2.6, FLAME["gas"], w=0.8)
    flame(see, 5.0, 4.0, 4.6, FLAME["Na"], w=1.1)
    for u, v in ((1.2, 7.6), (8.7, 1.4), (1.3, 1.5)):
        do.circle((u, v), 0.62, color=YELLOW, fill=tint(YELLOW, 0.75), width=0.8)
        do.label((u, v), r"\mathrm{Na}", pos="center", size="footnotesize", tick=True)
    do.circle((4.4, 4.6), 2.5, color=YELLOW, fill=tint(YELLOW, 0.9), width=0.9)
    for y in (3.4, 5.9):
        do.segment((2.7, y), (5.9, y), color="ink", width=1.6)
    electron(do, 4.3, 3.68, r=0.27)
    do.arrow((4.3, 5.8), (4.3, 4.1), color="ink", width=1.4)
    ripple(do, (5.0, 4.6), (9.6, 5.6), INK["yellow"], waves=4, high=0.3, width=1.6)
    for y, t in ((6.9, r"\lambda = 589\,\mathrm{nm}"), (4.7, r"E = \dfrac{1240}{589}\,\mathrm{eV}"), (2.4, rf"E = {packet(589.0):.2f}\,\mathrm{{eV}}")):
        says.label((5.0, y), t, pos="center")
