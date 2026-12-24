"""F6, Chapter 4, fig:phg-charcoal. Calx and charcoal before, metal and a little ash afterwards, and the phlogiston that is handed over."""

from _f6_04 import COAL, FULL, GREY, INK, POWDER, WOOD, figure, heap, ingot, marks, math, page, say


@figure("f6-04-calx-and-charcoal", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="On the left a white heap with the word calx and black lumps with the word charcoal. A bow with grey marks goes from "
            "the charcoal to the calx. An arrow goes to the right side. There lie a shining bar with the word metal, which holds "
            "grey marks now, and a very small grey heap with the word ash.")
def calx_and_charcoal(c):
    page(c, FULL, 2.2)
    c.segment((0.3, 1.2), (6.0, 1.2), color=WOOD, width=1.8)
    c.segment((7.9, 1.2), (13.2, 1.2), color=WOOD, width=1.8)
    heap(c, 1.6, 1.22, 1.9, 0.95, POWDER, k=0.85)
    say(c, 1.6, 0.65, "calx, a dull earth", size="normalsize")
    for u, v, r in ((4.0, 1.5, 0.32), (4.62, 1.48, 0.3), (5.2, 1.5, 0.32), (4.32, 1.98, 0.3), (4.9, 1.98, 0.3)):
        pts = [(u + r * (1 + 0.12 * (-1) ** k) * math.cos(math.pi * k / 4 + 0.3), v + r * 0.9 * math.sin(math.pi * k / 4 + 0.3)) for k in range(8)]
        c.polygon(pts, color=INK, fill=COAL, width=0.8)
    marks(c, [(3.95, 1.55), (4.6, 1.45), (5.2, 1.55), (4.3, 2.02), (4.92, 1.95)])
    say(c, 4.6, 0.65, "charcoal", size="normalsize")
    c.path([(4.55, 2.55), (4.3, 3.35), (3.1, 3.75), (2.1, 3.3), (1.75, 2.45)], color=GREY, width=1.6, arrow="->", smooth=True)
    marks(c, [(3.95, 4.0), (3.1, 4.15), (2.3, 3.95)])
    say(c, 3.1, 4.75, "phlogiston goes across", color=GREY, size="normalsize")
    c.arrow((6.3, 2.0), (7.6, 2.0), color=INK, width=1.8)
    ingot(c, 9.5, 1.22, 2.2, 0.6)
    marks(c, [(8.75, 1.5), (9.15, 1.6), (9.55, 1.45), (9.95, 1.6)])
    say(c, 9.45, 0.65, "metal, it shines", size="normalsize")
    heap(c, 12.2, 1.22, 0.7, 0.2, GREY)
    say(c, 12.2, 0.65, "a little ash", size="normalsize")
