"""A1, Chapter 6, fig:act-lab-table. The table of the data lab with two rows done."""

import math

from _a1_06 import ONE, STRUT, TWO, W, davies, limiting, page, tint

from chb.figlib import FULL, figure

HEADS = (r"$m$", r"$\sqrt{m}$", "measured", "limiting", "error", "Davies", "error")
DONE = ((0.01, 0.903), (0.1, 0.779))
SIGNED = lambda v: ("+" if v > 0 else "$-$") + f"{abs(v):.1f} \\%"


@figure("a1-06-data-lab-table", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with seven columns: the molality, its root, the measured value, the limiting law with its error, Davies with its error. The rows for 0.01 and 0.1 are done, the rows for 0.5 and "
            "1.0 are empty.")
def table(c):
    page(c, FULL, 1.75)
    wide, high, x0, top = (W - 0.2) / 7, 0.72, 0.1, 4.2
    rows = [[f"{m:g}", f"{math.sqrt(m):.3f}", f"{g:.3f}", f"{limiting(1, m):.3f}", SIGNED(100 * (limiting(1, m) / g - 1)), f"{davies(1, m):.3f}",
             SIGNED(100 * (davies(1, m) / g - 1))] for m, g in DONE] + [["0.5", "", "0.681", "", "", "", ""], ["1.0", "", "0.657", "", "", "", ""]]
    c.polygon([(x0, top - high), (x0 + 7 * wide, top - high), (x0 + 7 * wide, top), (x0, top)], fill=tint("#6B7280", 0.85), color=None, layer=0)
    for a, b, ink in ((3, 5, TWO), (5, 7, ONE)):
        c.polygon([(x0 + a * wide, top - 5 * high), (x0 + b * wide, top - 5 * high), (x0 + b * wide, top - high), (x0 + a * wide, top - high)], fill=tint(ink, 0.93), color=None, layer=0)
    for r in range(6):
        c.segment((x0, top - r * high), (x0 + 7 * wide, top - r * high), color="muted", width=0.7)
    for k in range(8):
        c.segment((x0 + k * wide, top), (x0 + k * wide, top - 5 * high), color="muted", width=0.7)
    for r, row in enumerate([HEADS, *rows]):
        for k, words in enumerate(row):
            if words:
                c.text((x0 + (k + 0.5) * wide, top - (r + 0.5) * high), words if words.startswith("$") and r == 0 else STRUT + words)
    c.text((W / 2, 0.25), STRUT + "$m$ in mol/kg", color="mutedtext")
