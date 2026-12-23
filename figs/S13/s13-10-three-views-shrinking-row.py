"""S13, Chapter 10, fig:tre-three-views-shrinking-row. Sodium, aluminium and chlorine in the three views."""

from _s13_10 import RADIUS, Z, counts, disc

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"
K = 0.0098
assert RADIUS["Na"] > RADIUS["Al"] > RADIUS["Cl"]


@figure("s13-10-three-views-shrinking-row", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three panels. What you see: a soft grey lump of sodium with one bright cut face, a sheet of aluminium, a flask with pale yellow-green chlorine. What the particles do: "
            "three discs, one smaller than the other, with 11, 13 and 17 plus charges in the nucleus. What the symbols say: Na 2, 8, 1 and 166 pm; Al 2, 8, 3 and "
            "121 pm; Cl 2, 8, 7 and 102 pm.")
def views(*cs):
    see, do, say = ch.three_views(*cs, height=11.4)
    ys = (9.3, 5.4, 1.9)
    see.polygon([(3.2, 8.3), (6.6, 8.1), (7.2, 9.6), (5.6, 10.6), (3.4, 10.1)], fill="#9A9A94", color="ink", width=0.7)
    see.polygon([(6.6, 8.1), (7.2, 9.6), (5.6, 10.6), (5.2, 9.0)], fill="#E9E9E6", color="ink", width=0.7)
    see.polygon([(2.4, 4.4), (6.6, 4.4), (8.0, 6.2), (3.8, 6.2)], fill="#D3D6D9", color="ink", width=0.7)
    see.path([(3.2, 4.4), (4.6, 6.2)], color="white", width=1.6)
    see.circle((5.0, 1.75), 1.25, fill=tint("#C9D86A", 0.25), color="ink", width=0.7)
    see.polygon([(4.65, 2.9), (5.35, 2.9), (5.35, 3.7), (4.65, 3.7)], fill="white", color="ink", width=0.7)
    for y, s in zip(ys, ("Na", "Al", "Cl"), strict=True):
        disc(do, 5.0, y, RADIUS[s] * K * 1.05, "")
        do.label((5.0, y), rf"{Z[s]}+", pos="center", color="#BE123C")
        say.label((5.0, y + 0.45), rf"\mathrm{{{s}}}\quad {',\\ '.join(map(str, counts(Z[s])))}", pos="center")
        say.text((5.0, y - 0.55), f"radius {RADIUS[s]} pm", pos="center")
