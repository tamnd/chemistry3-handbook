"""A3, Chapter 5, fig:glw-wrong-bottles. Copper water and tonic water, looked through and looked at from the side."""

from _a3_05 import BACK, FULL, GLASS, GREY, blend, page, rect, words

from chb.figlib import figure


@figure("a3-05-misconception-glow-and-colour", size=(FULL, 3.6), kind="drawing",
        alt="Four pictures of a glass in two rows and two columns. The columns are copper water and tonic water. In the upper "
            "row the glasses stand before a white wall: copper water is blue, tonic water is clear. In the lower row they "
            "stand before something dark, with daylight from the left: copper water is dark, tonic water shines blue at its "
            "left edge.")
def fig(c):
    page(c, FULL, 3.6)
    words(c, 5.0, 8.65, "copper water")
    words(c, 10.2, 8.65, "tonic water")
    for y0, dark, rows in ((4.6, False, ("through it,", "white wall")), (0.55, True, ("from the side,", "dark behind,", "light from left"))):
        words(c, 0.1, y0 + 2.4, *rows, pos="right", color="mutedtext")
        for x0, tonic in ((3.0, False), (8.2, True)):
            rect(c, x0, y0, x0 + 4.6, y0 + 3.7, color=GREY, fill="#1F2937" if dark else "#FFFFFF", k=0.12 if dark else 0, width=0.8, layer=BACK)
            a, b, low, high = x0 + 1.5, x0 + 3.3, y0 + 0.35, y0 + 2.75
            n = 36
            for i in range(n):
                if dark and tonic:
                    k = 0.95 * 10 ** (-2.4 * i / n)
                    fill = blend("#6EB4FF", "#313A48", k)
                else:
                    fill = "#1E2F45" if dark else ("#F4F9FC" if tonic else "#7DB9E8")
                u, v = a + (b - a) * i / n, a + (b - a) * (i + 1) / n + (0.01 if i < n - 1 else 0)
                c.path([(u, low), (v, low), (v, high), (u, high)], closed=True, color=None, fill=fill, layer=BACK)
            ink = "#E5E7EB" if dark else GLASS
            c.path([(a, y0 + 3.2), (a, low), (b, low), (b, y0 + 3.2)], color=ink, width=1.6)
            c.segment((a, high), (b, high), color=ink, width=0.8)
            if dark:
                for y in (y0 + 0.9, y0 + 1.6, y0 + 2.3):
                    c.arrow((x0 + 0.25, y), (x0 + 1.25, y), color="#FDE68A", width=1.2)
