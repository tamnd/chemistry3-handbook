"""P6, Chapter 3, fig:prt-together. The ways of sample and store together as blocks side by side."""

from _p6_03 import FULL, GREY, MANY, STORE, box, levels, many_bar, page, words

from chb.figlib import figure


@figure("p6-03-sample-and-store-together", size=(FULL, 3.0), kind="drawing",
        alt="Four small pictures of a sample with a molecule on the states 0, 1, 2 and 3, each beside its store. "
            "Below them four blocks end to end with the widths 1, 0.6, 0.36 and 0.22. All blocks together are 2.18 "
            "times as wide as the first.")
def f(c):
    page(c, FULL, 3.0)
    a, scale = 0.6, 5.4
    wide = [a**j for j in range(4)]
    assert round(sum(wide), 2) == 2.18
    for j in range(4):
        x = 0.65 + 3.2 * j
        levels(c, x, x + 0.8, 4.4, 0.5, range(4), [1 if e == j else 0 for e in range(4)], r=0.1)
        box(c, x + 1.0, 4.3, x + 2.5, 6.3, fill=STORE)
        words(c, x + 1.75, 5.5, "store", color=STORE)
        words(c, x + 1.75, 4.95, ("full", "pays 1", "pays 2", "pays 3")[j], color=STORE)
        words(c, x + 1.25, 3.85, f"state {j}")
    x = 0.65
    for j, w in enumerate(wide):
        many_bar(c, x, 2.0, x + w * scale, 3.1, won=j % 2 == 0)
        if w * scale > 1:
            words(c, x + w * scale / 2, 3.4, ("1", "0.6", "0.36", "0.22")[j], color=MANY)
        x += w * scale
    c.path([(0.65, 1.75), (0.65, 1.55), (0.65 + scale, 1.55), (0.65 + scale, 1.75)], width=0.9, color=GREY)
    words(c, 0.65 + scale / 2, 1.2, "ways with the sample in its lowest state", color=GREY)
    c.path([(0.65, 0.85), (0.65, 0.65), (x, 0.65), (x, 0.85)], width=0.9, color=MANY)
    words(c, (0.65 + x) / 2, 0.3, "all ways together: $Q$ = 2.18 times as many", color=MANY)
