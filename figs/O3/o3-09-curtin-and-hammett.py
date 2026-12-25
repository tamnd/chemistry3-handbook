"""O3, Chapter 9, fig:cuh-curtin-and-hammett. The papers behind the chapter by their years, with how far they were opened."""

from _o3_09 import GREY, page, say

from chb.figlib import FULL, figure


@figure("o3-09-curtin-and-hammett", size=(FULL, 2.9), kind="story",
        alt="A line of years from 1978 to 1990 and, after a gap, 2026. 1980: the crystal, told by the tutorial. 1982: Halpern, abstract "
            "read. 1983: Seeman, title only. 1984: Perrin and Seeman, title only. 1986: Seeman, title only. 1987: the pressure, told by "
            "the tutorial. 2026: the tutorial, read in parts.")
def views(c):
    page(c, FULL, 2.9)
    READ, TOLD, TITLE = "#0F6868", "#1D4ED8", GREY
    at = lambda year: 0.6 + (year - 1979) * 1.2
    y = 3.75
    c.segment((0.3, y), (10.75, y), color=GREY, width=1.2)
    c.segment((10.95, y), (13.2, y), color=GREY, width=1.2)
    for x in (10.75, 10.95):
        c.segment((x - 0.08, y - 0.2), (x + 0.08, y + 0.2), color=GREY, width=1.0)
    for x, year, lines, up, ink in ((at(1980), 1980, ("crystal", "of X"), 1, TOLD), (at(1982), 1982, ("Halpern", "abstract"), 1, READ), (at(1983), 1983, ("Seeman,", "a review"), -1, TITLE),
                                    (at(1984), 1984, ("Perrin,", "Seeman"), 1, TITLE), (at(1986), 1986, ("Seeman,", "for teachers"), -1, TITLE),
                                    (at(1987), 1987, ("pressure,", "Landis, Halpern"), 1, TOLD), (12.1, 2026, ("tutorial,", "read in parts"), -1, READ)):
        c.segment((x, y), (x, y + 0.5 * up), color=ink, width=0.9)
        c.circle((x, y), 0.1, n=36, fill=ink, color=ink, width=0.6)
        for i, t in enumerate((r"\textbf{" + str(year) + "}", *lines)):
            say(c, x, y + (1.65 - 0.43 * i if up > 0 else -0.78 - 0.43 * i), t, color=ink)
    for x, t, ink in ((0.6, "read, all or in part", READ), (5.2, "told by the tutorial", TOLD), (9.8, "title only", TITLE)):
        c.circle((x, 0.6), 0.1, n=36, fill=ink, color=ink, width=0.6)
        say(c, x + 0.25, 0.6, t, pos="right", color=ink)
