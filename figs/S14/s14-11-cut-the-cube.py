"""S14, Chapter 11, fig:gia-cut-the-cube. Cubes of atoms, cut open to show the inside, and the share on the surface."""

from _s14_11 import LONE, STRUT, page

from chb.figlib import FULL, figure

DARK, PALE = "#0F6868", "#DCE7E7"


def share(n):
    return 100 * (n ** 3 - (n - 2) ** 3) / n ** 3


assert [round(share(n), 1) for n in (3, 4, 10)] == [96.3, 87.5, 48.8]


@figure("s14-11-cut-the-cube", size=(FULL, 2.35), kind="crystal",
        alt="Cuts through the middle of three cubes of atoms. The first has 10 atoms on a side, with one row of dark atoms round many pale ones, 49 in 100 atoms of the cube are on its surface. "
            "The second has 6 atoms on a side, 70 in 100. The third has 4 atoms on a side, 88 in 100, and only four pale atoms are left in the cut.")
def cut_the_cube(c):
    page(c, FULL, 2.35)
    a, y0 = 0.4, 1.5
    for x0, n, words in ((0.5, 10, "49 in 100"), (6.1, 6, "70 in 100"), (10.4, 4, "88 in 100")):
        assert words == f"{share(n):.0f} in 100"
        for i in range(n):
            for j in range(n):
                edge = i in (0, n - 1) or j in (0, n - 1)
                c.circle((x0 + a * (i + 0.5), y0 + a * (j + 0.5)), 0.19, n=36, fill=DARK if edge else PALE, color="ink", width=0.5)
        m = max(x0 + a * n / 2, 0)
        c.text((m, 1.05), STRUT + f"{n} on a side")
        c.text((m, 0.5), STRUT + words, color=LONE)
