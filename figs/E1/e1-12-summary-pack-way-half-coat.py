"""E1, Chapter 12, fig:pil-summary. The chapter in four pictures: the pack, the way, the half and the coat."""

from _e1 import page
from _e1_12 import ACTIVE, COAT, grain, grains, in_lens, lens, person, tint, words

from chb.figlib import FULL, figure

HALVES = [16, 8, 4, 2]
assert all(a == 2 * b for a, b in zip(HALVES, HALVES[1:], strict=False))


@figure("e1-12-summary-pack-way-half-coat", size=(FULL, 2.25), kind="drawing",
        alt="Four pictures. The pack: a tablet cut open with a few dark grains among many pale ones. The way: a person tinted red from head to toe. The half: columns with 16, 8, 4 and 2 balls. The coat: a tablet "
            "with a violet coat, whole, and the word whole.")
def four(c):
    page(c, FULL, 2.25)
    for k, (t, u) in enumerate((("the pack", "helpers and one that acts"), ("the way", "it goes everywhere"), ("the half", "a share, not an amount"), ("the coat", "it waits, or it is slow"))):
        x = 1.75 + 3.32 * k
        words(c, x, 5.4, t, color=(ACTIVE, ACTIVE, ACTIVE, COAT)[k])
        words(c, x, 0.3, u, color="mutedtext", size="footnotesize")
    p = (1.75, 2.9)
    c.path(lens(p, 2.9, 1.6), closed=True, color="ink", width=1.0, fill="white")
    for _, ring, n in grains(in_lens(p, 2.9, 1.6, rim=0.06), (0.2, 2.0, 3.3, 3.8), step=0.36):
        grain(c, ring, "active" if n % 7 == 3 else "helper")
    person(c, (5.07, 0.75), 0.54, fill=tint(ACTIVE, 0.6))
    for k, n in enumerate(HALVES):
        for i in range(n):
            c.circle((7.35 + 0.78 * k + 0.27 * (i % 2), 1.5 + 0.3 * (i // 2)), 0.12, color="ink", width=0.4, fill=ACTIVE)
    c.segment((7.05, 1.3), (10.1, 1.3), color="ink", width=0.8)
    p = (11.71, 2.9)
    c.path(lens(p, 2.6, 1.3), closed=True, color=COAT, width=4.5, fill="white")
    words(c, *p, "stays whole", color=COAT)
