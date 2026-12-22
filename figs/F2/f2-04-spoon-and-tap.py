"""F2, Chapter 4, fig:wei-spoon-and-tap. The last grains with a tap of the finger, and the way of what was too much."""

from _f2_04 import PUSH, SOLID, STEEL, boat, grains, hand, heap, jar, scale, tint

from chb.figlib import FULL, figure


@figure("f2-04-spoon-and-tap", size=(FULL, 2.35), panels=2, cols=2, kind="drawing",
        alt="A: a spatula with a little powder over a boat on a scale that shows 4.93 grams. A finger taps the spatula, and single grains fall. "
            "B: from a boat with too much powder an arrow leads to a waste cup, and the path back to the bottle is crossed out.")
def spoon_and_tap(a, b):
    a.view(-3.2, 4.2, -0.1, 5.1)
    b.view(-3.7, 3.7, -0.1, 5.1)
    top = scale(a, 0, 0, "4.93 g", w=3.6, h=0.95)
    boat(a, 0, top, 1.9, 0.38)
    heap(a, 0, top + 0.03, 1.2)
    a.path([(0.0, 2.72), (0.62, 2.62), (3.9, 3.22), (3.88, 3.36), (0.62, 2.78)], closed=True, fill=tint(STEEL, 0.5), width=0.8)
    heap(a, 0.36, 2.72, 0.5, 0.14)
    grains(a, [(-0.04, 2.55), (0.03, 2.25), (-0.03, 1.95)])
    hand(a, (1.75, 3.08), 52, 0.72)
    a.caption = "a finger taps"
    boat(b, 0, 2.7, 1.9, 0.38)
    heap(b, 0, 2.73, 1.3)
    jar(b, -2.5, 0, 1.4, 1.6, fill=0.6)
    b.text((-2.5, 1.62), "bottle", pos="above", gap=3)
    b.path([(1.9, 1.15), (2.0, 0), (3.0, 0), (3.1, 1.15)], width=1.0)
    grains(b, [(2.2, 0.06), (2.45, 0.06), (2.6, 0.06), (2.8, 0.06)])
    b.text((2.5, 1.2), "waste", pos="above", gap=3)
    b.path([(0.95, 2.45), (1.55, 2.1), (1.8, 1.85)], color=SOLID, width=1.6, arrow="->")
    b.path([(-0.95, 2.45), (-1.5, 2.3), (-1.75, 2.18)], color="muted", width=1.6, arrow="->")
    b.path([(-1.55, 2.62), (-1.15, 2.08)], color=PUSH, width=2.0)
    b.path([(-1.55, 2.08), (-1.15, 2.62)], color=PUSH, width=2.0)
    b.caption = "never back"
