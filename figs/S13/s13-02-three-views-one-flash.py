"""S13, Chapter 2, fig:foi-one-flash. One flash in the three views."""

from _s13 import page  # noqa: F401
from _s13_02 import FLASH, PROTON, alpha

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"


@figure("s13-02-three-views-one-flash", size=(FULL, 1.9), panels=3, share=False, kind="three-views",
        alt="Three pictures. What you see: a dark round field with one point of light. What the particles do: one alpha particle "
            "hits a grain of the screen, and light leaves the grain. What the symbols say: one flash is one particle, and "
            "a tally of twelve strokes stands for twelve particles in one minute.")
def one_flash(see, do, symbols):
    ch.three_views(see, do, symbols)
    see.circle((5, 4.6), 3.7, fill="#0B1220", color="muted", width=1.0)
    see.circle((6.1, 5.6), 0.42, fill="#3F6212", color=None)
    see.circle((6.1, 5.6), 0.2, fill=FLASH, color=None)
    for i in range(7):
        for j in range(2):
            do.circle((6.3 + 0.95 * j, 1.5 + 0.98 * i), 0.47, fill=tint("#4D7C0F", 0.75), color="#4D7C0F", width=0.5)
    do.circle((6.3, 4.44), 0.47, fill=FLASH, color="#4D7C0F", width=1.0)
    alpha(do, 1.4, 4.44, 0.42)
    do.arrow((2.0, 4.44), (5.6, 4.44), color=PROTON, width=1.3)
    for u, v in ((1.9, 1.5), (2.3, 0.0), (1.9, -1.5)):
        do.arrow((7.75, 4.44 + 0.3 * v), (7.75 + 0.85 * u, 4.44 + 1.1 * v), color="#4D7C0F", width=0.9)
    do.text((3.4, 5.0), "fast", pos="above", gap=3)
    do.text((8.6, 6.7), "light", pos="above", gap=3)
    symbols.text((5, 7.2), "1 flash = 1 particle", pos="center")
    for g in range(3):
        n = 5 if g < 2 else 2
        for k in range(min(n, 4)):
            symbols.segment((1.5 + 2.7 * g + 0.45 * k, 3.7), (1.5 + 2.7 * g + 0.45 * k, 5.5), color="ink", width=1.3)
        if n == 5:
            symbols.segment((1.2 + 2.7 * g, 3.9), (3.15 + 2.7 * g, 5.3), color="ink", width=1.3)
    symbols.text((5, 2.2), "12 particles in 1 minute", pos="center")
