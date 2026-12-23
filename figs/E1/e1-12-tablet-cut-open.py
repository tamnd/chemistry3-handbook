"""E1, Chapter 12, fig:pil-cut-open. A tablet cut open, on paper: grains of the active ingredient between grains of the helpers."""

from _e1 import page
from _e1_12 import COAT, grain, grains, hashed, in_lens, lens, tint, words

from chb.figlib import FULL, figure


@figure("e1-12-tablet-cut-open", size=(FULL, 2.0), kind="drawing",
        alt="A tablet from its side, cut through, much enlarged. A violet skin goes round a mosaic of grains. About one grain in four is dark red with a white dot, "
            "the active ingredient. Most are pale, the filler. Some are blue-grey with a bar and swell in water.")
def cut_open(c):
    page(c, FULL, 2.0)
    p, w, h = (4.6, 2.54), 8.6, 4.5
    c.path(lens(p, w, h), closed=True, color=COAT, width=3.4, fill=tint("#D9C7A0", 0.8))
    found = {}
    for m, ring, n in grains(in_lens(p, w, h, rim=0.13), (0.2, 0.0, 9.2, 5.2), 0.5, seed=7):
        u = hashed(n, 11)
        kind = "active" if u < 0.25 else "swell" if u < 0.37 else "helper"
        grain(c, ring, kind)
        if m[0] > 7.0:
            found.setdefault(kind, []).append(m)
    ys = {"active": 3.75, "helper": 2.55, "swell": 1.35}
    say = {"active": ("active ingredient", "acts on the body"), "helper": ("filler and binder", "size, and holding together"),
           "swell": ("disintegrant", "swells in water")}
    for kind, y in ys.items():
        at = min(found[kind], key=lambda m: abs(m[1] - y) + 0.4 * abs(m[0] - 8.0))
        c.segment(at, (9.45, y), color="ink", width=0.7)
        words(c, 9.55, y, say[kind][0], pos="right")
        words(c, 9.55, y - 0.42, say[kind][1], pos="right", color="mutedtext")
    c.segment((7.15, 4.56), (9.45, 4.75), color="ink", width=0.7)
    words(c, 9.55, 4.75, "skin of the tablet", pos="right")
