"""S15, Chapter 4, fig:kar-before-and-after. The numbers of the two lists, and the letter with a bar for a doubled number."""

from _s15 import MARK, page, table

from chb.figlib import FULL, figure

OLD, NEW = {"H": 1, "C": 6, "N": 14, "O": 8}, {"H": 1, "C": 12, "N": 14, "O": 16}
NAME = {"H": "hydrogen", "C": "carbon", "N": "nitrogen", "O": "oxygen"}
assert OLD["H"] + OLD["O"] == 9 and 2 * NEW["H"] + NEW["O"] == 18


def barred(el):
    def cell(c, x, y):
        c.text((x, y), el, size="large")
        c.segment((x - 0.21, y), (x + 0.21, y), width=0.9)
    return cell


def plain(el):
    return lambda c, x, y: c.text((x, y), el, size="large")


@figure("s15-04-before-and-after", size=(0.95 * FULL, 2.0), kind="drawing",
        alt="A table with the old list, the new list and the letter. Hydrogen 1 and 1, letter H. Carbon 6 and 12, the letter C with a bar through it. Nitrogen 14 and 14, letter N. Oxygen 8 and 16, the letter O with a bar through it. Water: HO with 9, and H2O with 18.")
def lists(c):
    page(c, 0.95 * FULL, 2.0)
    rows = [[NAME[e], str(OLD[e]), str(NEW[e]), plain(e) if OLD[e] == NEW[e] else barred(e)] for e in NAME]
    rows.append(["water", r"$\mathrm{HO} = 9$", r"$\mathrm{H_2O} = 18$", None])
    table(c, 0.4, 4.9, [3.1, 2.9, 2.9, 3.1], rows, heads=["", "old list", "new list", "letter"], high=0.76, head=0.62, colours=[None, MARK, None, MARK, None])
