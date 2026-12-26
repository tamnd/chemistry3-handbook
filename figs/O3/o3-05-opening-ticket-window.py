"""O3, Chapter 5, fig:hid-opening-ticket-window. Few people, and the clerk waits; a crowd, and the crowd waits."""

from _o3 import GREY, STRUT, tint
from _o3_05 import page, person

from chb.figlib import FULL, figure


@figure("o3-05-opening-ticket-window", size=(FULL, 1.9), kind="drawing",
        alt="A drawing in two parts. On the left one person stands at a ticket window and the clerk waits. On the right a long row of people stands at the same window.")
def views(c):
    page(c, FULL, 1.9)
    for x0, title, n in ((0.3, "few people: the clerk waits", 1), (6.9, "a crowd: the people wait", 9)):
        c.rounded_rect(x0, 0.35, x0 + 6.25, 4.1, 0.12, color=GREY, width=0.8)
        c.text((x0 + 3.125, 4.42), STRUT + title)
        c.segment((x0 + 0.2, 0.75), (x0 + 6.05, 0.75), color="ink", width=1.0)
        # the booth with its window, the clerk and the clock
        c.path([(x0 + 0.3, 0.75), (x0 + 0.3, 3.55), (x0 + 1.75, 3.55), (x0 + 1.75, 0.75)], color="ink", width=1.1)
        c.rounded_rect(x0 + 0.5, 1.75, x0 + 1.75, 3.0, 0.02, color="ink", width=0.9, fill=tint("#B45309", 0.88))
        c.circle((x0 + 1.0, 2.55), 0.2, fill=tint("#B45309", 0.6), color="#B45309", width=0.9)
        c.path([(x0 + 0.65, 1.75), (x0 + 0.72, 2.2), (x0 + 1.28, 2.2), (x0 + 1.35, 1.75)], color="#B45309", width=0.9, fill=tint("#B45309", 0.6))
        c.segment((x0 + 0.45, 1.75), (x0 + 2.0, 1.75), color="ink", width=1.6)
        c.text((x0 + 1.02, 3.27), STRUT + "tickets", size="footnotesize")
        for k in range(n):
            person(c, x0 + 2.35 + 0.42 * k, 0.75, 1.45 if k % 2 else 1.35)
        c.text((x0 + 3.95, 3.6), STRUT + "10 seconds for each ticket", color="mutedtext")
    c.text((3.0 + 1.0, 2.75), STRUT + "twice the people:", color="ink")
    c.text((3.0 + 1.0, 2.3), STRUT + "twice the tickets", color="ink")
    c.text((10.85, 3.0), STRUT + "twice the people:", color="ink")
    c.text((10.85, 2.56), STRUT + "still 6 tickets in a minute", color="ink")
