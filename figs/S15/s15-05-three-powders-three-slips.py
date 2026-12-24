"""S15, Chapter 5, fig:pct-three-powders. Three dishes with white powders, and their slips from a laboratory."""

from _s15 import page
from _s15_05 import dish, slip, slip_of, words

from chb.figlib import FULL, figure

SLIPS = (("A", {"C": 1, "H": 2, "O": 1}), ("B", {"Na": 1, "Cl": 1}), ("C", {"Ca": 1, "C": 1, "O": 3}))
assert [p for _, a in SLIPS for _, p in slip_of(a)] == ["40.0", "6.7", "53.3", "39.3", "60.7", "40.0", "12.0", "48.0"]


@figure("s15-05-three-powders-three-slips", size=(FULL, 2.1), kind="story",
        alt="Three dishes with white powders, and over each dish a slip of paper. Dish A: C 40.0, H 6.7, O 53.3 percent. Dish B: Na 39.3, Cl 60.7 percent. Dish C: Ca 40.0, C 12.0, O 48.0 percent.")
def f(c):
    page(c, FULL, 2.1)
    for x, (name, atoms) in zip((2.3, 6.67, 11.0), SLIPS, strict=True):
        slip(c, x, 5.2, slip_of(atoms))
        dish(c, x, 0.75, w=3.0)
        words(c, x, 0.32, f"dish {name}")
