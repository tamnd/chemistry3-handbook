"""T4, Chapter 1, notes. The time of the volume in three rows."""

from _t4_01 import BACK, FULL, GREY, MASS, RIGHT, WRONG, figure, page, tint, words

H = 3.35
LEARNED = [(1856, "mauve", 1), (1869, "alizarin", 0), (1897, "indigo", 2), (1913, "ammonia", 1), (1933, "polyethylene", 0), (1991, "lithium battery", 0)]
TROUBLE = [(1921, "Oppau", 1), (1974, "Flixborough", 0), (1976, "Seveso", 1), (1984, "Bhopal", 0)]
LAW = [(1863, "Alkali Act", 1), (1877, "German patent law", 0), (1982, "Seveso rules", 0), (1987, "Montreal", 1), (2006, "REACH", 0)]


@figure("t4-01-line-1856-to-2026", size=(FULL, H), kind="drawing",
        alt="A line of time from 1856 to 2026 with three rows. What the works learned to make: mauve 1856, alizarin 1869, indigo 1897, ammonia 1913, polyethylene 1933, lithium battery 1991. What went wrong: Oppau 1921, Flixborough 1974, Seveso 1976, Bhopal 1984. What the law said: Alkali Act 1863, German patent law 1877, Seveso rules 1982, Montreal 1987, REACH 2006.")
def way(c):
    page(c, FULL, H)
    at = lambda y: 0.9 + 11.6 * (y - 1856) / 170
    for title, row, y, colour in (("what the works learned to make", LEARNED, 6.1, MASS), ("what went wrong", TROUBLE, 3.65, WRONG), ("what the law said", LAW, 1.2, RIGHT)):
        c.rounded_rect(0.1, y - 0.35, 13.35, y + 2.0, 0.12, color=None, width=0, fill=tint(colour, 0.93), layer=BACK)
        words(c, 6.7 if y < 6 else 9.0, y + 1.68, title, colour=colour)
        c.segment((0.5, y), (12.95, y), color=colour, width=1.2)
        for year, what, up in row:
            x = at(year)
            c.circle((x, y), 0.1, color=colour, width=1.0, fill=colour)
            h = 0.42 + 0.42 * up
            left = what in ("Flixborough", "Seveso rules", "Seveso")
            c.segment((x, y), (x, y + h - 0.15), color=colour, width=0.8)
            t = f"{year} {what}" if not left else f"{what} {year}"
            words(c, x + (0.08 if left else -0.08), y + h, t, pos="left" if left else "right")
    for year in (1856, 1900, 1950, 2000, 2026):
        c.segment((at(year), 0.6), (at(year), 0.7), color=GREY, width=0.8)
        words(c, at(year), 0.35, str(year), colour="mutedtext")
