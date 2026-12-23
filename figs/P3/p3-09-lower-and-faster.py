"""P3, Chapter 9, fig:ice-lower-faster. Four things in the wrong field: how far they could fall, and how long they wait."""

from _p3_09 import GIBBS, STOCK, page, rect, words

from chb.figlib import FULL, figure

ROWS = (("diamond", "25 °C, 1 bar", 2.90, "nobody has seen it change"), ("liquid water", "−10 °C, 1 bar", 0.213, "until a seed falls in"),
        ("needles of sulfur", "25 °C, 1 bar", 0.08, "a while"), ("rhombic sulfur, heated fast", "114 °C, 1 atm", 0.02, "minutes"))


@figure("p3-09-lower-and-faster", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Four rows. Diamond at 25 degrees could fall by 2.90 kilojoules per mole, and nobody has seen it change. Water at minus 10 degrees could fall by 0.21 and waits for a seed. Needles of sulfur could fall by 0.08 and wait a while. Rhombic sulfur heated fast could fall by 0.02.")
def rows(c):
    page(c, FULL, 2.9)
    assert round(1.09 * (114.5 - 95.5) / 1000, 2) == 0.02 and round(1.09 * (95.5 - 25) / 1000, 2) == 0.08
    words(c, 0.1, 6.85, "what", "mutedtext", pos="right")
    words(c, 5.0, 6.85, "how far it could fall, kJ/mol", "mutedtext", pos="right")
    words(c, 13.35, 6.85, "how long it waits", "mutedtext", pos="left")
    c.segment((0.0, 6.45), (13.46, 6.45), color="ink", width=1.0)
    for k, (name, where, v, wait) in enumerate(ROWS):
        y = 5.55 - 1.5 * k
        words(c, 0.1, y + 0.25, name, pos="right", size="small")
        words(c, 0.1, y - 0.25, where, "mutedtext", pos="right", size="footnotesize")
        w = 2.5 * v / 2.9
        rect(c, 5.0, y - 0.3, 5.0 + w, y + 0.3, GIBBS, None)
        words(c, 5.15 + w, y, f"{v:.2f}", GIBBS, pos="right")
        words(c, 13.35, y, wait, pos="left", size="small")
        if k < 3:
            c.segment((0.0, y - 0.75), (13.46, y - 0.75), color=STOCK, width=0.4)
