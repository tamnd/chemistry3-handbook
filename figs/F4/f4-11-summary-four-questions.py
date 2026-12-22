"""F4, Chapter 11, fig:han-summary. The four questions that lead from a drawing to a letter, with L-cysteine."""

from _f4_11 import GOOD, PLACE, centre, drawn, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
CYS = {"CH2SH": (150, "-"), "COOH": (30, "-"), "NH2": (242, "w"), "H": (298, "h")}


@figure("f4-11-summary-four-questions", size=(FULL, 2.9), aspect="auto", kind="map",
        alt="Four fields with L-cysteine. 1, which atom: the carbon with four different groups. 2, who ranks higher: NH2 1, CH2SH 2, COOH 3, H 4. "
            "3, where is the lowest: H is on the broken wedge, behind the page. 4, which way round: from 1 over 2 to 3 with the clock, R.")
def summary_four_questions(c):
    page(c, FULL, 2.9)
    assert drawn(CYS) == "R"
    words = (("1. Which atom?", ("four different", "groups")), ("2. Who ranks higher?", ("the first", "difference", "decides")),
             ("3. Where is the lowest?", ("behind: read;", "in front: take", "the other", "letter")), ("4. Which way round?", ("with the clock", r"\emph{R}")))
    w, h = 6.68, 3.62
    for k, (title, more) in enumerate(words):
        x, y = 0.05 + w * (k % 2), 7.32 - h * (k // 2)
        c.rounded_rect(x + 0.05, y - h + 0.1, x + w - 0.05, y, 0.12, color="muted", fill=tint(PLACE[4], 0.96), width=0.6)
        c.text((x + 0.25, y - 0.35), rf"\strut\textbf{{{title}}}", pos="right")
        o = (x + 2.15, y - 2.05)
        if k == 0:
            c.circle(o, 0.22, n=40, fill=tint(GOOD, 0.35), color=None)
        if k == 2:
            c.circle((o[0] + 0.42, o[1] - 0.8), 0.3, n=40, fill=tint("accent", 0.7), color=None)
        centre(c, o, CYS, "R", size=0.9, ranks=k > 0, turn=k == 3, away=0.36)
        for j, s in enumerate(more):
            c.text((x + 4.15, y - 1.15 - 0.45 * j), rf"\strut {s}", pos="right", color="mutedtext", size="small")
