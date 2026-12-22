"""F1, Chapter 3, fig:bal-propane-three-views. The propane flame: what you see, what the particles do, what the symbols say."""

from _f1_03 import FLAME, GREEN, PROPANE, SHAPES, check, excess

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them
NU = check(FLAME, (-1, -5, 3, 4), ("C", "H", "O"))


@figure("f1-03-propane-three-views", size=(FULL, 2.7), panels=3, kind="three-views",
        alt="Three panels. What you see: a gas burner with a blue flame. What the particles do: one propane molecule and five oxygen molecules above, "
            "three carbon dioxide and four water molecules below. What the symbols say: the balanced equation, and the column -1, -5, 3, 4.")
def propane_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=11)
    see.path([(3.0, 0.8), (7.0, 0.8), (7.0, 3.6), (6.2, 4.3), (3.8, 4.3), (3.0, 3.6)], closed=True, fill=tint("#4C7391", 0.55), width=1.1)
    see.text((5, 2.3), "propane", pos="center")
    see.path([(4.6, 4.3), (5.4, 4.3), (5.4, 5.3), (4.6, 5.3)], closed=True, fill="muted", width=0.9)
    see.path([(4.0, 5.3), (6.0, 5.3), (6.0, 5.9), (4.0, 5.9)], closed=True, fill="muted", width=0.9)
    for x, h, w in ((4.3, 2.6, 0.42), (5.0, 3.6, 0.5), (5.7, 2.6, 0.42)):
        for s, col in ((1.0, tint("#2F6DB5", 0.45)), (0.55, tint("#2F6DB5", 0.05))):
            pts = [(x, 5.9), (x + w * s, 5.9 + 0.3 * h * s), (x + 0.5 * w * s, 5.9 + 0.7 * h * s), (x, 5.9 + h * s), (x - 0.5 * w * s, 5.9 + 0.7 * h * s),
                   (x - w * s, 5.9 + 0.3 * h * s)]
            see.polygon(pts, fill=col, color="none", width=0)
    ch.molecule(do, (2.15, 8.6), "C3H8", r=0.5, shapes=SHAPES)
    for x, y in ((5.1, 9.8), (7.05, 9.8), (9.0, 9.8), (6.0, 8.1), (8.0, 8.1)):
        ch.molecule(do, (x, y), "O2", r=0.46)
    do.arrow((5, 6.7), (5, 5.3), width=1.2)
    for x in (1.9, 5.0, 8.1):
        ch.molecule(do, (x, 3.9), "CO2", r=0.46)
    for x in (1.4, 3.8, 6.2, 8.6):
        ch.molecule(do, (x, 1.7), "H2O", r=0.46)
    symbols.label((5, 9.7), r"\mathrm{C_3H_8 + 5\,O_2}", pos="center")
    symbols.arrow((5, 8.9), (5, 7.9), width=1.1)
    symbols.label((5, 7.1), r"\mathrm{3\,CO_2 + 4\,H_2O}", pos="center")
    for i, (s, n) in enumerate(zip(FLAME, NU, strict=True)):
        symbols.label((5.6, 5.2 - 1.15 * i), ch.tex(s), pos="left", gap=0)
        symbols.label((7.3, 5.2 - 1.15 * i), str(n), pos="left", gap=0, color=GREEN)
    assert excess(PROPANE, NU) == [0, 0, 0]
