"""S15, Chapter 4, fig:kar-page-of-1858. Ten rows of the table on page 9 of cannizzaro1858: the molecule and the shares of the elements."""

from _s15 import MARK, page, table
from _s15_04 import ELEMENTS, SHARE, num

from chb.figlib import FULL, figure

ROWS = ("hydrogen", "oxygen", "nitrogen", "chlorine", "hydrogen chloride", "water", "ammonia", "carbon monoxide", "carbon dioxide", "diethyl ether")


@figure("s15-04-page-of-1858", size=(FULL, 2.75), kind="drawing",
        alt="A table with ten gases, the number of the molecule and the shares of hydrogen, carbon, nitrogen, oxygen and chlorine. Hydrogen 2: 2. Oxygen 32: 32. Nitrogen 28: 28. Chlorine 71: 71. Hydrogen chloride 36.5: 1 and 35.5. Water 18: 2 and 16. "
            "Ammonia 17: 3 and 14. Carbon monoxide 28: 12 and 16. Carbon dioxide 44: 12 and 32. Ether 74: 10, 48 and 16.")
def page_of(c):
    page(c, FULL, 2.75)
    rows = [["ether" if g == "diethyl ether" else g, num(SHARE[g]["molecule"]), *(num(SHARE[g][e]) if e in SHARE[g] else None for e in ELEMENTS)] for g in ROWS]
    table(c, 0.2, 6.8, [3.7, 2.2, 1.4, 1.4, 1.4, 1.4, 1.4], rows, heads=["gas or vapour", "molecule", *ELEMENTS], high=0.59, head=0.62, colours=[MARK if k % 2 else None for k in range(10)])
