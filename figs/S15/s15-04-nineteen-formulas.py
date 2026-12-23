"""S15, Chapter 4, fig:kar-nineteen-formulas. Four lines of the list of nineteen formulas on page 58 of kekule1861."""

from _s15 import page, table

from chb.figlib import FULL, figure

# the formula, its name in the list, and the atoms C, H, O in it
LINES = ((r"$\mathrm{C_4H_4O_4}$", "empirical formula", (4, 4, 4)), (r"$\mathrm{C_4H_3O_3 + HO}$", "dualistic formula", (4, 3 + 1, 3 + 1)),
         (r"$\mathrm{C_4H_3O_4\,.\,H}$", "hydrogen acid theory", (4, 3 + 1, 4)), (r"$\mathrm{C_4H_4 + O_4}$", "nucleus theory", (4, 4, 4)))
assert {a for _, _, a in LINES} == {(4, 4, 4)} and 4 * 6 + 4 + 4 * 8 == 60


@figure("s15-04-nineteen-formulas", size=(0.9 * FULL, 1.6), kind="drawing",
        alt="A table with four formulas for one acid. C4H4O4, the empirical formula. C4H3O3 + HO, the dualistic formula. C4H3O4 . H, the hydrogen acid theory. C4H4 + O4, the nucleus theory.")
def nineteen(c):
    page(c, 0.9 * FULL, 1.6)
    table(c, 0.2, 3.9, [5.4, 6.2], [[f, n] for f, n, _ in LINES], heads=["formula", "name in the list"], high=0.76, head=0.62)
