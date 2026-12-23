"""S15, Chapter 4, fig:kar-hydrogen-is-one. Three choices of the unit: all numbers move, and the ratio stays. The still picture of
interactive/hydrogen-is-one."""

from _s15 import MARK, page, table

from chb.figlib import FULL, figure

UNITS = (1, 2, 0.5)
ROWS = {"half a molecule of hydrogen": 1, "one atom of carbon": 12, "one atom of oxygen": 16, "one molecule of water": 18}


@figure("s15-04-hydrogen-is-one", size=(FULL, 1.9), kind="drawing",
        alt="A table with three choices for half a molecule of hydrogen: 1, 2 and one half. Then an atom of carbon is 12, 24 and 6. An atom of oxygen is 16, 32 and 8. A molecule of water is 18, 36 and 9. The last row is oxygen divided by hydrogen, and it is 16 each time.")
def units(c):
    page(c, FULL, 1.9)
    rows = [[t, *(f"{v * u:g}" for u in UNITS)] for t, v in ROWS.items()]
    assert rows[3][1:] == ["18", "36", "9"]
    rows.append(["oxygen divided by hydrogen", *(f"{16 * u / u:g}" for u in UNITS)])
    table(c, 0.3, 4.6, [5.2, 2.5, 2.5, 2.5], rows, heads=["", "his choice", "another one", "a third one"], high=0.76, head=0.6, colours=[None, None, None, None, MARK])
