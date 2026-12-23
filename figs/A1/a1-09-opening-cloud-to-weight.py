"""A1, Chapter 9, fig:grv-opening. A white cloud, the settled solid a day later, and the dry solid."""

from _a1_09 import STRUT, W, floor_layer, glass, head, heap, page, snow, watch_glass

from chb.figlib import FULL, figure

H = 2.1


@figure("a1-09-opening-cloud-to-weight", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three pictures. At the moment of mixing a glass is full of white. A day later the liquid is clear and a white layer lies on the floor of the glass. Then a small white "
            "heap lies dry on a watch glass.")
def opening(c):
    page(c, FULL, H)
    s = W / 3
    head(c, [(i + 0.5) * s for i in range(3)], 4.95, ("the first second", "a day later", "washed and dry"))
    top = glass(c, 0.5 * s, 0.9, 2.9, 3.4, 0.78, "#EEF2F7")
    snow(c, 0.5 * s - 1.42, 0.93, 0.5 * s + 1.42, top, 215, 0.075, 5, width=0.3)
    glass(c, 1.5 * s, 0.9, 2.9, 3.4, 0.78)
    floor_layer(c, 1.5 * s, 0.92, 2.86, 0.42, 3)
    watch_glass(c, 2.5 * s, 1.0, 3.0)
    heap(c, 2.5 * s, 0.93, 1.9, 0.62)
    for i, t in enumerate(("a white cloud", "a clear liquid, a white floor", "it can lie on a balance")):
        c.text(((i + 0.5) * s, 0.35), STRUT + t, color="mutedtext")
