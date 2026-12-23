"""S13, Chapter 5, fig:fla-misconception-line-level. Four lines of hydrogen: wrong with four steps, right with five steps and four drops."""

from _s13 import page
from _s13_05 import HYDROGEN, LINES, SEEN, step, strip
from _s13_lines import colour

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-misconception-line-level", size=(FULL, 2.62), kind="energy-profile",
        alt="Two drawings for the same four lines of hydrogen. The wrong one, with a cross, has four steps, one for each line, and no arrows. The right one, with a tick, has the five steps 2 to 6 and four arrows that end on step 2, one arrow for each line.")
def pair(c):
    page(c, FULL, 2.62)
    for x0 in (0.3, 7.0):
        s = strip(c, x0, x0 + 5.8, 0.35, 0.75, "H", 390, 700, 1.8)
        c.rounded_rect(x0 - 0.2, 0.12, x0 + 6.0, 6.45, 0.12, color="muted", width=0.7)
        if x0 < 1:
            for j, nm in enumerate(sorted(SEEN.values())):
                c.segment((x0 + 0.9, 2.0 + 0.95 * j), (x0 + 4.9, 2.0 + 0.95 * j), color=colour(nm), width=2.0)
        else:
            y = lambda e: 1.75 + 1.18 * (e + 3.40)
            for n in range(2, 7):
                step(c, x0 + 0.75, x0 + 5.4, y(HYDROGEN[n - 1]), width=1.2)
                c.text((x0 + 0.63, y(HYDROGEN[n - 1]) + {6: 0.12, 5: -0.06}.get(n, 0)), str(n), pos="left", gap=0, size="small")
            for j, n in enumerate((6, 5, 4, 3)):
                c.arrow((x0 + 1.4 + 1.05 * j, y(HYDROGEN[n - 1])), (x0 + 1.4 + 1.05 * j, y(HYDROGEN[1]) + 0.04), color=colour(SEEN[n]), width=2.0)
    for x, words, ink in ((3.2, r"four lines, four steps", "#B91C1C"), (9.9, r"four lines, five steps", "#15803D")):
        c.text((x, 6.0), rf"\strut {words}", gap=0)
        m, u = 6.0, x + 2.4
        if x < 5:
            c.segment((u - 0.16, m - 0.16), (u + 0.16, m + 0.16), color=ink, width=2.2)
            c.segment((u - 0.16, m + 0.16), (u + 0.16, m - 0.16), color=ink, width=2.2)
        else:
            c.path([(u - 0.18, m), (u - 0.04, m - 0.16), (u + 0.24, m + 0.2)], color=ink, width=2.2)
