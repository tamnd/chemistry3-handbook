"""F4, Chapter 3, fig:sal-three-views. Red iron oxide in three views, with 12 iron ions and 18 oxide ions."""

from _f4_tags import tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"
RED = "#8E2F22"


@figure("f4-03-three-views-iron-oxide", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of red iron oxide. What you see: a heap of red powder on a dish. What the particles do: "
            "rows of large oxide ions with two negative charges, and between them smaller iron ions with three "
            "positive charges, 18 and 12 of them. What the symbols say: Fe2O3 means two iron ions for each three "
            "oxide ions.")
def three_views_iron_oxide(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.curve([(1.6, 2.9), (2.7, 4.0), (3.9, 5.7), (5.0, 6.3), (6.2, 5.5), (7.3, 4.0), (8.4, 2.9)], color=RED, width=1.0,
              fill=RED, closed=True)
    for x, y in ((3.6, 4.1), (4.4, 5.1), (5.2, 4.3), (5.6, 5.3), (6.3, 4.4), (4.7, 3.6), (3.1, 3.5), (6.9, 3.6), (5.6, 3.4)):
        see.circle((x, y), 0.09, fill=tint(RED, 0.45), color=tint(RED, 0.45), width=0.3)
    see.path([(0.7, 3.2), (1.5, 2.35), (8.5, 2.35), (9.3, 3.2)], width=1.2)
    see.text((5, 1.2), "a red powder", pos="center", color="muted")
    n = [0, 0]
    for i in range(6):
        for j in range(5):
            iron = j % 2 == 1
            el.atom(do, (1.0 + 1.6 * i, 1.0 + 1.85 * j), "Fe" if iron else "O", r=0.76 if iron else 0.79,
                    charge=3 if iron else -2, size="scriptsize")
            n[iron] += 1
    assert n == [18, 12] and 12 * 3 == 18 * 2
    symbols.label((5, 7.4), ch.tex("Fe2O3", "s"), pos="center")
    symbols.label((5, 5.1), r"2\ \mathrm{Fe^{3+}}\ \text{for each}\ 3\ \mathrm{O^{2-}}", pos="center")
    symbols.label((5, 3.6), r"2\times 3 = 3\times 2", pos="center")
    symbols.text((5, 1.9), "a ratio, not a molecule", pos="center", color="muted")
