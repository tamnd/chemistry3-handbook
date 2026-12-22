"""F2, Chapter 12, fig:nbk-what-i-saw. What was seen, and what was thought."""

from _f2_12 import OK, PAPER, hand, said

from chb.figlib import FULL, figure, tint

ROWS = [("a white solid is left in the dish", "it is the salt"), ("a clip has a brown spot", "it is rust"), ("small bubbles on the wall of the glass", "the water gives off air"),
        ("the display stays at 12.6 g for a day", "it is dry"), ("the liquid is clear", "all the sand is out")]
HIGH = 0.75 + 0.62 * len(ROWS)


@figure("f2-12-what-i-saw", size=(FULL, HIGH / 2.54), kind="graph",
        alt="A table with two columns. " + " ".join(f"Seen: {a}. Thought: {b}." for a, b in ROWS))
def what_i_saw(c):
    c.view(0, 13.46, 0, HIGH)
    top = HIGH - 0.72
    c.polygon([(0.05, 0.05), (7.6, 0.05), (7.6, top), (0.05, top)], fill=PAPER, color=None)
    c.polygon([(8.4, 0.05), (13.4, 0.05), (13.4, top), (8.4, top)], fill=tint(OK, 0.9), color=None)
    c.text((0.3, HIGH - 0.34), r"\strut\textbf{What I saw}", pos="right", gap=0, size="small")
    c.text((8.65, HIGH - 0.34), r"\strut\textbf{What I think}", pos="right", gap=0, size="small", color=OK)
    for i, (a, b) in enumerate(ROWS):
        y = top - 0.31 - 0.62 * i
        hand(c, 0.3, y, a, size="small")
        c.arrow((7.7, y), (8.3, y), width=0.9)
        said(c, 8.65, y, b, size="small")
        if i:
            c.segment((0.05, y + 0.31), (13.4, y + 0.31), color="light", width=0.6)
