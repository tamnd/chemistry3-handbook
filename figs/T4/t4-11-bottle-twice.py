"""T4, Chapter 11, fig:btx-bottle-twice. PET bottles in the European Union in 2018, Mt."""

from _t4_11 import FULL, POLY, RIGHT, WRONG, arrow, f, figure, page, rect, tint, words

H = 2.95
SOLD, GOT, MADE, AGAIN = 3.4, 2.1, 1.35, 0.28 * 1.35


@figure("t4-11-bottle-twice", size=(FULL, H), kind="graph", aspect="auto",
        alt="A band that becomes narrower from left to right: 3.4 million tonnes sold, 2.1 collected, 1.35 made into flakes, 0.38 bottles again. Three branches go down: not collected 1.3, lost in cleaning 0.75, trays, fibres and straps 0.97.")
def draw(c):
    page(c, FULL, H)
    k, top = 0.95, 6.2
    xs = (0.9, 4.3, 7.7, 11.1)
    vals = (SOLD, GOT, MADE, AGAIN)
    inks = (POLY, POLY, POLY, RIGHT)
    for i, (x, v, name, ink) in enumerate(zip(xs, vals, ("sold", "collected", "clean flakes", "bottles again"), inks, strict=True)):
        x1 = xs[i + 1] if i < 3 else 12.9
        rect(c, x, top - k * v, x1 - 0.75 if i < 3 else x1, top, ink, 0.9, tint(ink, 0.6))
        if i < 3:
            w = vals[i + 1]
            c.polygon([(x1 - 0.75, top), (x1, top), (x1, top - k * w), (x1 - 0.75, top - k * w)], fill=tint(ink, 0.75), color=None)
            lost = v - w
            a, b = top - k * w, top - k * v
            c.segment((x1 - 0.72, a - 0.03), (x1 - 0.72, b), color=WRONG, width=3.0)
            arrow(c, [(x1 - 0.67, (a + b) / 2), (x1 - 0.42, (a + b) / 2), (x1 - 0.42, 1.55)], colour=WRONG, width=1.6)
            words(c, x1 - 0.42, 0.95, [["not collected", f"{lost:.1f}"], ["lost in cleaning", f"{lost:.2f}"], ["trays, fibres, straps", f"{lost:.2f}"]][i], colour=WRONG)
        words(c, (x + (x1 - 0.75 if i < 3 else x1)) / 2, top + 0.4, name)
        words(c, (x + (x1 - 0.75 if i < 3 else x1)) / 2, top - k * v / 2 if v > 1 else top - k * v - 0.35, f"{v:.2f}".rstrip("0"))
