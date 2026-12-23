"""A2, Chapter 12, fig:hnd-three-views. Two bottles with one label, two forms, two letters and one list of lines."""

from chb.figlib import style

from _a2_12 import CARBON, FULL, bottle, carbon_lines, carvones, chem, figure, it, models, words

COLOURS = "real"
W, H = 4.36, 5.3


@figure("a2-12-three-views-hand", size=(FULL, 2.75), panels=3, kind="three-views",
        alt="Three views of the two carvones. What you see: two brown bottles with the same label. What the particles do: two models that are mirror images. What the "
            "symbols say: the letters R and S, and between them only one row of ten lines.")
def three_views(see, do, symbols):
    chem.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    bottle(see, 1.13, 1.5, "carvone")
    bottle(see, 3.23, 1.5, "carvone")
    words(see, W / 2, 0.45, "one word on both", "mutedtext")
    r, s, xyz, back = carvones()
    models.molecule(do, r, scale=0.36, at=(W / 2, 4.1), xyz=xyz)
    models.molecule(do, s, scale=0.36, at=(W / 2, 1.9), xyz=back)
    do.segment((0.25, 3.0), (W - 0.25, 3.0), color="muted", width=0.8, dash="dashed")
    do.fixed = 0
    words(do, W / 2, 0.45, "two forms", "mutedtext")
    for x, a in ((1.0, "R"), (W - 1.0, "S")):
        words(symbols, x, 4.6, it(a), size="large")
    x = lambda v: 0.35 + (210 - v) / 210 * (W - 0.7)
    symbols.segment((x(210), 1.7), (x(0), 1.7), color="ink", width=0.6)
    for v in carbon_lines():
        symbols.segment((x(v), 1.7), (x(v), 3.1), color=CARBON, width=0.7)
    for a, b in ((1.0, 1.6), (W - 1.0, W - 1.6)):
        symbols.arrow((a, 4.25), (b, 3.35), color="muted", width=1.0)
    words(symbols, W / 2, 1.3, "10 lines", CARBON)
    words(symbols, W / 2, 0.45, "two letters, one list", "mutedtext")
