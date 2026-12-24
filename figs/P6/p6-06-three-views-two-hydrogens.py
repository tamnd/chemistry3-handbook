"""P6, Chapter 6, fig:oph-three-views. A gas whose heat is measured, two kinds of molecules, two ladders."""

from _p6_06 import ENERGY, EVEN, FULL, GREY, ODD, SMALL, h2, ladder, page, places, rect, words

from chb.figlib import figure


@figure("p6-06-three-views-two-hydrogens", size=(FULL, 2.9), kind="three-views",
        alt="Three views. What you measure: a closed vessel of hydrogen gas with a heater wire and a thermometer. What the molecules "
            "are: ortho with two arrows side by side, para with two opposed arrows. What you compute with: two ladders, even J "
            "and odd J, with a gap between them.")
def f(c):
    page(c, FULL, 2.9)
    for x, a, b in ((2.15, "what you measure", "the heat of a cold gas"), (6.6, "what the molecules are", "two kinds"),
                    (11.1, "what you count with", "two ladders of turning")):
        words(c, x, 7.0, a)
        words(c, x, 6.57, b, size=SMALL, color=GREY)
    for x in (4.35, 8.85):
        c.segment((x, 0.3), (x, 7.1), color=GREY, width=0.5)
    rect(c, 0.6, 1.4, 3.7, 5.0, width=1.4)
    for i, p in enumerate(places(4, 10, 0.95, 2.35, 2.75, 4.7, 0.55)):
        h2(c, *p, i % 4 > 0, turn=57 * i, r=0.12, arrows=False)
    c.path([(0.2, 1.75), (1.1, 1.75), (1.25, 2.0), (1.5, 1.5), (1.75, 2.0), (2.0, 1.5), (2.25, 2.0), (2.4, 1.75), (2.9, 1.75),
            (2.9, 0.95)], color=ENERGY, width=1.3)
    rect(c, 3.02, 2.6, 3.14, 5.75, color="ink", fill="#FFFFFF", k=0.0, width=0.8)
    rect(c, 3.02, 2.6, 3.14, 4.2, color=ENERGY, fill=ENERGY, k=0.2, width=0.5)
    words(c, 1.75, 0.95, "energy in", color=ENERGY)
    words(c, 2.85, 5.5, "degrees up", color=ENERGY, pos="left")
    h2(c, 5.75, 4.75, True, r=0.42)
    words(c, 6.8, 4.95, "ortho", pos="right", color=ODD)
    words(c, 6.8, 4.5, "side by side", pos="right", size=SMALL, color=GREY)
    h2(c, 5.75, 2.4, False, r=0.42)
    words(c, 6.8, 2.6, "para", pos="right", color=EVEN)
    words(c, 6.8, 2.15, "opposed", pos="right", size=SMALL, color=GREY)
    ladder(c, 10.0, 1.3, 0.225, (0, 2, 4), 1, EVEN, gap=0.19, wide=0.13)
    ladder(c, 12.25, 1.3, 0.225, (1, 3), 1, ODD, gap=0.19, wide=0.13)
    words(c, 10.0, 0.6, "even $J$", color=EVEN)
    words(c, 12.25, 0.6, "odd $J$", color=ODD)
    c.segment((11.2, 1.0), (11.2, 5.95), color=GREY, width=0.7, dash="dashed")
