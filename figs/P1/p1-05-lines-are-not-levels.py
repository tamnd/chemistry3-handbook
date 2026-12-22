"""P1, Chapter 5, fig:lin-lines-are-not-levels. Two answers to the question of the opening. Four lines, drawn as four levels
(the first idea of many students, ivanjek2015), and four lines as four jumps between five levels."""

from _p1_05 import CODES, Strip, colour

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

COLS = [colour(w, 0.95) for w, _ in CODES["H"]]


@figure("p1-05-lines-are-not-levels", size=(FULL, 2.5), kind="drawing",
        alt="Two drawings above one strip with four lines. Drawing A has four levels, and an arrow joins each level with one "
            "line. Drawing B has five levels. Four arrows start on the upper four and all end on the lowest, and each arrow "
            "is joined with one line.")
def lines_are_not_levels(c):
    for x0, head in ((0.0, "Drawing A"), (7.3, "Drawing B")):
        c.text((x0, 4.75), head, pos="right", gap=0)
        s = Strip(c, x0, x0 + 5.9, 0, 0.7, lo=390, hi=680).ground().lines(CODES["H"], width=2.0)
        if x0 == 0:
            for k, (w, _) in enumerate(CODES["H"]):
                y = 1.75 + 0.72 * k
                c.segment((x0, y), (x0 + 5.9, y), color="ink", width=1.4)
                c.arrow((s.x(w), y - 0.03), (s.x(w), 0.76), color=COLS[k], width=1.4)
            c.text((x0 + 2.95, 4.2), "four lines, so four levels", pos="center", size="footnotesize")
        else:
            ys = (3.1, 3.52, 3.76, 3.92)
            c.segment((x0, 1.3), (x0 + 5.9, 1.3), color="ink", width=1.4)
            for k, (w, _) in enumerate(CODES["H"]):
                c.segment((x0, ys[k]), (x0 + 5.9, ys[k]), color="ink", width=1.0)
                c.arrow((s.x(w), ys[k]), (s.x(w), 1.35), color=COLS[k], width=1.6)
                c.segment((s.x(w), 1.25), (s.x(w), 0.72), color=COLS[k], width=0.7, dash="dashed")
            c.text((x0 + 2.95, 4.25), "four lines, so four jumps", pos="center", size="footnotesize")
