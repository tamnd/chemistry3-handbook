"""Q1, If you had it once, fig:q1-week-plan. Ten weeks as a table: the question, what to read, what to do with a pencil."""

from _q1_00 import PLUS, STRUT, W, page, tint

from chb.figlib import FULL, figure

ROWS = [("Why does an atom not fall in?", "1.1 to 1.5", "the size of hydrogen"),
        ("What does a wall do to a wave?", "2.1, 2.2, 2.4", "the levels of one box"),
        ("What does a function say?", "3.1 to 3.4", "one average, one share"),
        ("What does an orbital look like?", "5.1 to 5.5", "a radial graph and its area"),
        ("Why are there rows in the table?", "6.1 to 6.5", "one swap, and its sign"),
        ("Why is a guess always too high?", "7.1 to 7.3", "one knob, then two functions"),
        ("What does the other electron cost?", "8.1 to 8.3", "helium with three bills"),
        ("What holds two protons together?", "10.1 to 10.3", "a sum, a square, two areas"),
        (r"Who sits where in H\textsubscript{2}?", "11.1 to 11.3", "four terms, and the mixture"),
        ("How does a program begin?", "13.1 to 13.5", "two rounds from the card")]
HEAD = ("the question", "read", "with a pencil")
COLS = (1.35, 6.9, 9.1)
H = 0.6


@figure("q1-00-week-plan", size=(FULL, 2.7), aspect="auto", kind="map",
        alt="A table with ten rows, one for each week. " + " ".join(f"{k}: {q} Sections {r}; {p}.".replace(r"\textsubscript{2}", "₂") for k, (q, r, p) in enumerate(ROWS, 1)))
def week(c):
    page(c, FULL, 2.7)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 6.5), STRUT + t, pos="right", size="small", color="muted", gap=0)
    for k, row in enumerate(ROWS):
        y = 5.93 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(PLUS, 0.93), color=None)
        c.circle((0.65, y), 0.22, fill=PLUS, color=None)
        c.text((0.65, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", size="small", gap=0)
