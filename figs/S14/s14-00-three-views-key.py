"""S14, How to use this book, fig:s14-three-views-key. Dry ice, the solid form of carbon dioxide, in the three views."""

from _s14 import LONE, SHARED
from _s14_11 import carbon_dioxide

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("s14-00-three-views-key", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Dry ice in three views. What you see: a white block on a plate, with low fog around it. What the particles are: nine separate molecules, each with a "
            "dark ball between two red ones. What the symbols say: the Lewis structure of CO2 with two double lines, and CO2(s) with an arrow to CO2(g).")
def key(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    for x, y, r in ((1.9, 2.6, 0.75), (2.9, 2.35, 0.6), (7.3, 2.4, 0.7), (8.2, 2.7, 0.65), (6.6, 2.2, 0.5)):
        see.circle((x, y), r, fill="#E8EDF2", color=None)
    see.path([(0.9, 2.2), (9.1, 2.2), (7.9, 1.7), (2.1, 1.7)], closed=True, fill="#C9D3DC", color="#5A6470", width=1.2)
    see.path([(3.0, 2.2), (6.4, 2.2), (6.4, 5.2), (3.0, 5.2)], closed=True, fill="#FFFFFF", color="#5A6470", width=1.2)
    see.path([(6.4, 2.2), (7.4, 2.9), (7.4, 5.9), (6.4, 5.2)], closed=True, fill="#DCE3E9", color="#5A6470", width=1.2)
    see.path([(3.0, 5.2), (6.4, 5.2), (7.4, 5.9), (4.0, 5.9)], closed=True, fill="#F3F6F8", color="#5A6470", width=1.2)
    see.text((5.0, 0.8), "a camera can show it", size="footnotesize")
    for i in range(3):
        for j in range(3):
            carbon_dioxide(do, (2.0 + 3.0 * i, 2.6 + 2.45 * j), 35 if (i + j) % 2 else 125, reach=0.95, r=0.4)
    do.text((5.0, 0.8), "nine of them, drawn", size="footnotesize")
    for x, sign in ((2.3, "O"), (5.0, "C"), (7.7, "O")):
        symbols.label((x, 6.4), rf"\mathrm{{{sign}}}", pos="center")
    for side in (-1, 1):
        for off in (-0.17, 0.17):
            symbols.segment((5.0 + side * 0.6, 6.4 + off), (5.0 + side * 2.0, 6.4 + off), color=SHARED, width=1.6)
        for turn in (-1, 1):
            for off in (-0.2, 0.2):
                # two lone pairs on each oxygen atom, above and below the letter
                symbols.circle((5.0 + side * 2.7 + off, 6.4 + turn * 0.95), 0.1, fill=LONE, color=None)
    symbols.label((5.0, 3.6), r"\mathrm{CO_2(s)}\ \rightarrow\ \mathrm{CO_2(g)}", pos="center")
    symbols.text((5.0, 0.8), "a few short signs", size="footnotesize", color=SHARED)
