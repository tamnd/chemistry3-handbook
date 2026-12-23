"""S13, Chapter 8, fig:men-forecasts-that-failed. Three elements that Mendeleev foretold and that do not exist."""

from _s13 import page
from _s13_08 import no

from chb.figlib import FULL, figure, tint

THREE = (("ekacadmium", ("mass about 155", "density about 11", "oxide with one O"), "a place under cadmium"),
         ("gas y", ("lighter than hydrogen,", "mass at most 0.4", "said to be in the sun"), "a new place at the edge"),
         ("gas x", ("mass about one millionth", "of hydrogen,", "said to be everywhere"), "a new place at the edge"))


@figure("s13-08-forecasts-that-failed", size=(FULL, 2.3), kind="drawing",
        alt="Three slips with a cross. Ekacadmium: mass about 155, density about 11, an oxide with one oxygen; a place under cadmium. Gas y: "
            "lighter than hydrogen, mass at most 0.4, said to be in the sun; a new place at the edge. Gas x: mass about one millionth of "
            "hydrogen, said to be everywhere; a new place at the edge.")
def failed(c):
    page(c, FULL, 2.3)
    for k, (name, lines, place) in enumerate(THREE):
        x = 0.15 + 4.45 * k
        c.rounded_rect(x, 1.2, x + 4.25, 5.5, 0.1, color="muted", width=1.0, dash="dashed", fill=tint("#6B7280", 0.94))
        c.text((x + 0.25, 4.95), rf"\textbf{{{name}}}", pos="right", gap=0)
        no(c, x + 3.8, 4.95, 0.18)
        for i, t in enumerate(lines):
            c.text((x + 0.25, 4.0 - 0.75 * i), t, pos="right", gap=0, size="footnotesize")
        c.text((x + 2.12, 0.65), place, size="footnotesize", color="mutedtext")
