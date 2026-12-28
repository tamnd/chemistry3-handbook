"""T4, Chapter 4, Section 1. From a table to a works in four years."""

from _t4_04 import FAR, FAST, FULL, figure, rect, tint, words

H = 2.0
STOPS = ((1909, "a table in Karlsruhe", "8 percent of ammonia,", "a few drops"), (1913, "a works at Oppau", "built for 30 t", "in a day"), (1920, "Haber in Stockholm", "with the prize", "of 1918"), (1932, "Bosch in Stockholm", "with the prize", "of 1931"))


@figure("t4-04-haber-then-bosch", size=(FULL, H), kind="drawing",
        alt="A line of time with four marks. 1909: a table in Karlsruhe, 8 percent of ammonia, a few drops. 1913: a works at Oppau, built for 30 tonnes a day. 1920: Haber speaks in Stockholm with the prize of 1918. 1932: Bosch speaks in Stockholm with the prize of 1931.")
def way(c):
    c.view(0, 2.54 * FULL, 1.0, 1.0 + 2.54 * H)
    y = 3.0
    c.path([(0.3, y), (13.2, y)], arrow="->", width=1.2)
    for k, (year, what, a, b) in enumerate(STOPS):
        x = 1.75 + 3.3 * k
        ink = FAR if k in (0, 2) else FAST
        c.circle((x, y), 0.13, color=ink, fill=ink)
        words(c, x, y + 0.45, str(year), colour=ink)
        words(c, x, y - 0.55, what)
        words(c, x, y - 1.05, a, colour="mutedtext")
        words(c, x, y - 1.5, b, colour="mutedtext")
    rect(c, 1.1, 4.2, 2.4, 4.3, fill=tint("#7C5A3A", 0.4))
    for x in (1.2, 2.3):
        c.segment((x, 3.8), (x, 4.2), width=1.4)
    c.rounded_rect(1.62, 4.3, 1.88, 5.05, 0.08, color=FAR, width=1.2, fill=tint(FAR, 0.7))
    for x, h in ((4.2, 1.5), (4.65, 1.8), (5.1, 1.6)):
        c.rounded_rect(x, 3.8, x + 0.32, 3.8 + h, 0.1, color=FAST, width=1.2, fill=tint(FAST, 0.7))
    rect(c, 5.55, 3.8, 6.4, 4.5, width=1.0, fill=tint(FAST, 0.85))
    for x, ink in ((8.35, FAR), (11.65, FAST)):
        c.circle((x, 4.45), 0.5, color="#B08900", width=1.4, fill=tint("#F2C94C", 0.45))
        c.circle((x, 4.45), 0.38, color="#B08900", width=0.7)
        words(c, x, 4.45, "prize")
