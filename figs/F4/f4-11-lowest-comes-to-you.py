"""F4, Chapter 11, fig:han-three-cases. The lowest group behind the page, in front of it, and in it."""

from _f4_11 import GROUPS, centre, clockwise, drawn, note, order, page

from chb.figlib import FULL, figure

COLOURS = "real"
BEHIND = {"OH": (90, "-"), "CH3": (330, "-"), "COOH": (232, "w"), "H": (188, "h")}
FRONT = {"OH": (90, "-"), "COOH": (330, "-"), "CH3": (232, "h"), "H": (188, "w")}
IN_PAGE = {"H": (90, "-"), "COOH": (330, "-"), "CH3": (232, "w"), "OH": (188, "h")}
CHANGED = {"OH": (90, "-"), "COOH": (330, "-"), "CH3": (232, "w"), "H": (188, "h")}


@figure("f4-11-lowest-comes-to-you", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Lactic acid in three positions, with the ranks. In the first H is on the broken wedge: the way from 1 over 2 to 3 goes against "
            "the clock, and the letter is S. In the second H is on the full wedge: the way goes with the clock, and the letter is S again. "
            "In the third H is on a plain line. It changes places with OH on the broken wedge, the way then goes with the clock, and the "
            "letter is S.")
def lowest_comes(c):
    assert "OH" in GROUPS
    page(c, FULL, 2.4)

    def read(g):
        three = [g[k][0] for k in order(tuple(g))[:3]]
        return "R" if clockwise(*three) else "S"

    assert [drawn(g) for g in (BEHIND, FRONT, IN_PAGE, CHANGED)] == ["S", "S", "S", "R"]
    assert [read(g) for g in (BEHIND, FRONT, CHANGED)] == ["S", "R", "R"]
    for x, g, turn in ((1.7, BEHIND, True), (5.05, FRONT, True), (8.45, IN_PAGE, False), (11.75, CHANGED, True)):
        centre(c, (x, 3.75), g, size=1.0, turn=turn)
    c.arrow((9.75, 3.9), (10.4, 3.9), color="muted", width=1.2)
    for x, line, words in ((1.7, "4 is behind the page", r"read \emph{S}, write \emph{S}"),
                           (5.05, "4 is in front of the page", r"read \emph{R}, write \emph{S}"),
                           (10.1, r"4 is in the page: exchange 4 and 1", r"read \emph{R}, write \emph{S}")):
        note(c, (x, 1.2), line, "ink")
        note(c, (x, 0.65), words)
