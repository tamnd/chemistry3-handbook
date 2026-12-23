"""E1, Chapter 12, fig:pil-buckets-frames. One round of the lab with the jug, and the row of five cups."""

from _e1 import page
from _e1_12 import GLASS, block, glass, tint, words

from chb.figlib import BACK, FULL, figure

COLOUR = "#B91C1C"
ROW = [20 * 0.5 ** k for k in range(5)]
assert ROW == [20, 10, 5, 2.5, 1.25]


def shade(drops):
    """The colour of water with this many drops in a full jug."""
    return tint(COLOUR, 0.12 + 0.88 * 0.5 ** (drops / 7))


def jug(c, x, y, level, drops):
    """A jug with lines at 100, 200, 300 and 400 mL, filled to `level` mL."""
    w, u = 1.5, 0.52
    if level:
        block(c, x, y, x + w, y + u * level / 100, color=None, fill=shade(drops), layer=BACK)
    c.path([(x - 0.12, y + 2.5), (x, y + 2.35), (x, y), (x + w, y), (x + w, y + 2.5)], color=GLASS, width=1.2)
    c.path([(x + w, y + 2.0), (x + w + 0.4, y + 1.9), (x + w + 0.4, y + 0.8), (x + w, y + 0.6)], color=GLASS, width=1.6)
    for k in range(1, 5):
        c.segment((x, y + u * k), (x + 0.3, y + u * k), color="ink", width=0.7)
        words(c, x - 0.1, y + u * k, str(100 * k), pos="left", size="scriptsize")


@figure("e1-12-lab-buckets-frames", size=(FULL, 2.1), kind="apparatus",
        alt="Four frames. One: a jug filled to 400 millilitres with 20 drops of red, and a cup beside it with the number 20. Two: half is out, the jug stands at 200. Three: filled up to 400 with clean water, "
            "paler, and a cup with the number 10. Four: a row of five cups from dark red to almost clear with the numbers 20, 10, 5, 2.5 and 1.25.")
def frames(c):
    page(c, FULL, 2.1)
    for k, (t, level, drops, cup) in enumerate((("1. colour and stir", 400, 20, 20), ("2. half goes out", 200, 20, None), ("3. fill up, stir", 400, 10, 10))):
        x = 0.72 + 3.35 * k
        jug(c, x, 0.6, level, drops)
        words(c, x + 0.95, 5.0, t)
        if cup:
            glass(c, x + 1.15, 3.35, 0.75, 1.0, 0.72, fill=shade(cup))
            words(c, x + 0.95, 3.8, str(cup), pos="left")
        else:
            c.arrow((x + 0.75, 2.0), (x + 0.75, 3.5), color="ink", width=1.0)
            words(c, x + 0.75, 3.8, "200 mL out")
    x = 10.35
    words(c, 11.85, 5.0, "4. the row")
    for k, d in enumerate(ROW):
        y = 3.85 - 0.82 * k
        glass(c, x + 0.65, y - 0.25, 0.75, 0.72, 0.52, fill=shade(d))
        words(c, x + 1.7, y + 0.08, f"{d:g}", pos="right")
