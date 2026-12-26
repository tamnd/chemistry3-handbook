"""S15, Chapter 9, fig:mlr-label-of-a-bottle. A bottle, and the table on its back."""

from _s15 import MARK, WATER, page, table
from _s15_09 import LABEL, words

from chb.figlib import FULL, figure, tint

SAY = ", ".join(f"{name} {mg}" for _, _, name, mg, _, _ in LABEL)


@figure("s15-09-label-of-a-bottle", size=(FULL, 2.7), kind="drawing",
        alt=f"A bottle of mineral water, and beside it the table of its label in large. Milligrams in each litre: {SAY}.")
def f(c):
    page(c, FULL, 2.7)
    x = 1.75
    c.path([(x - 1.15, 0.4), (x + 1.15, 0.4), (x + 1.15, 4.2), (x + 0.36, 5.4), (x + 0.36, 6.1), (x - 0.36, 6.1), (x - 0.36, 5.4), (x - 1.15, 4.2)],
           closed=True, width=1.3, fill=tint(WATER, 0.86))
    c.rounded_rect(x - 0.44, 6.1, x + 0.44, 6.5, 0.05, width=1.0, fill=tint(MARK, 0.5))
    c.path([(x - 1.15, 1.1), (x + 1.15, 1.1), (x + 1.15, 3.5), (x - 1.15, 3.5)], closed=True, width=0.8, fill="white")
    for k in range(7):
        y = 3.15 - 0.29 * k
        c.segment((x - 0.9, y), (x + 0.3, y), color="muted", width=0.8)
        c.segment((x + 0.6, y), (x + 0.9, y), color="muted", width=0.8)
    c.segment((x + 1.15, 3.5), (4.0, 5.9), color="muted", width=0.5)
    c.segment((x + 1.15, 1.1), (4.0, 0.45), color="muted", width=0.5)
    words(c, 8.55, 6.35, "Mineral water: what is in 1 litre")
    table(c, 4.0, 5.9, [2.2, 4.2, 2.7], [(f"${s}$", name, str(mg)) for _, s, name, mg, _, _ in LABEL], heads=["ion", "name", "milligrams"], high=0.7, head=0.55)
