"""F4, Chapter 4, fig:cpx-three-views. The orange cobalt salt in three views."""

from _f4_complex import brackets, free, octahedron, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
ORANGE = "#E07B12"


@figure("f4-04-three-views-cobalt", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of the orange cobalt salt. What you see: a heap of orange crystals on a dish. What the particles do: "
            "one cobalt in the middle with six ammonia molecules round it, in square brackets, and three chloride ions on "
            "their own. What the symbols say: Co(NH3)6 in square brackets, then Cl3, and the ions Co(NH3)6 3+ and 3 Cl-.")
def three_views_cobalt(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    for k, (x, y, s) in enumerate(((2.6, 3.1, 0.75), (4.0, 3.0, 0.8), (5.5, 3.1, 0.85), (7.0, 3.0, 0.7), (3.3, 4.2, 0.75),
                                   (4.8, 4.35, 0.85), (6.3, 4.2, 0.75), (4.1, 5.4, 0.7), (5.6, 5.5, 0.75), (4.9, 6.5, 0.6))):
        t = 0.25 * (-1) ** k
        top = [(x - s, y + t), (x - 0.2 * s, y + 0.75 * s), (x + s, y + 0.3 * s - t), (x + 0.2 * s, y - 0.3 * s)]
        low = [top[0], top[3], top[2], (x + 0.8 * s, y - 0.55 * s), (x + 0.1 * s, y - 0.95 * s), (x - 0.85 * s, y - 0.5 * s)]
        see.polygon(low, fill=ORANGE, color="#9A4F06", width=0.6)
        see.polygon(top, fill=tint(ORANGE, 0.35), color="#9A4F06", width=0.6)
    see.path([(0.7, 3.2), (1.5, 2.1), (8.5, 2.1), (9.3, 3.2)], width=1.2)
    see.text((5, 1.1), "orange crystals", pos="center", color="muted")
    octahedron(do, 4.6, 5.1, "Co", ["NH3"] * 6, s=2.05, r=0.78, m=0.72, size="scriptsize")
    brackets(do, 4.6, 5.1, "3+", w=3.1, h=3.1, arm=0.35)
    for p in ((9.05, 5.9), (9.05, 3.6), (7.3, 0.95)):
        free(do, p, "Cl", "-", r=0.72, size="scriptsize")
    symbols.label((5, 7.0), r"\mathrm{[Co(NH_3)_6]Cl_3}", pos="center")
    symbols.label((5, 5.0), r"\mathrm{[Co(NH_3)_6]^{3+}}", pos="center")
    symbols.label((5, 3.7), r"3\ \mathrm{Cl^-}", pos="center")
    symbols.text((5, 1.9), "one large ion,", pos="center", color="muted")
    symbols.text((5, 1.0), "three small ones", pos="center", color="muted")
