"""S15, Chapter 4, fig:kar-portrait-cannizzaro. A portrait of Stanislao Cannizzaro and some dates of his life (tilden1912)."""

from _s15 import MARK, page

from chb.figlib import FULL, figure, photo

DATES = ((1826, "born in Palermo"), (1851, "professor in Alessandria"), (1855, "professor in Genoa"), (1858, "the course is printed"),
         (1860, "speaks at Karlsruhe"), (1861, "professor in Palermo"), (1871, "professor in Rome"), (1910, "dies"))


@figure("s15-04-portrait-cannizzaro", size=(FULL, 2.75), kind="photograph",
        alt="On the left a portrait photograph of a man with a white beard in a chair. On the right a line of time from the top to the bottom: 1826 born in Palermo, 1851 professor in Alessandria, 1855 professor in Genoa, 1858 the course is printed, "
            "1860 speaks at Karlsruhe, 1861 professor in Palermo, 1871 professor in Rome, 1910 dies.")
def portrait(c):
    page(c, FULL, 2.75)
    photo.show(c, photo.read("photos/cannizzaro-portrait"), width=4.0, at=(0.6, 6.85), credit=False)
    c.text((0.6, 0.4), "Portrait printed in 1906, public domain", pos="right")
    x, top, low = 6.6, 6.6, 1.1

    def y(year):
        return top - (year - 1826) * (top - low) / 84

    c.segment((x, top), (x, low), color="ink", width=1.2)
    at = [y(a) for a, _ in DATES]
    lab = [6.6, 5.35, 4.8, 4.25, 3.7, 3.15, 2.6, 1.1]
    for (year, t), p, q in zip(DATES, at, lab, strict=True):
        c.circle((x, p), 0.08, color=MARK, fill=MARK, width=0.4)
        c.segment((x + 0.12, p), (x + 0.7, q), color="muted", width=0.6)
        c.text((x + 0.75, q), f"{year}  {t}", pos="right")
