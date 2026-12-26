"""P6, If you had it once, fig:p6-week-plan. Ten weeks as a table: the question, what to read, what to do with a pencil."""

from _p6 import STRUT, WAY, page, tint
from _p6_00 import CONTENT, W

from chb.figlib import FULL, figure

ROWS = [("What is a way?", ("1.1", "1.2"), "count three heads among five"),
        ("What is assumed?", ("1.3", "1.5"), "why nobody needs all ways"),
        ("Why are few molecules high?", ("2.1", "2.2"), "three players, four squares"),
        ("Who pays for the energy?", ("2.3", "2.5"), "a temperature from two shares"),
        ("What does the sum count?", ("3.1", "3.2"), "one sum with five terms"),
        ("Where is the entropy in it?", ("3.3", "3.4"), "a sum at two temperatures"),
        ("Why is there a factorial?", ("4.2", "4.3"), "beads with and without names"),
        ("Is my agreement a test?", ("4.4", "4.5"), "argon from its mass"),
        ("Which motion is awake?", ("5.1", "5.2", "5.4"), "the steps of one gas beside kT"),
        ("Where does K come from?", ("7.1", "7.2", "7.3"), "the card of HD")]
for _, _read, _ in ROWS:
    for _s in _read:
        _ch, _n = _s.split(".")
        assert len(list(CONTENT.glob(f"{int(_ch):02d}-*/{int(_n):02d}-*.md"))) == 1, _s
HEAD = ("the question", "read", "with a pencil")
COLS = (1.35, 6.5, 8.6)
H = 0.56


@figure("p6-00-week-plan", size=(FULL, 2.5), aspect="auto", kind="map",
        alt="A table with ten rows, one for each week. " + " ".join(f"{k + 1}: {q} Sections {', '.join(r)}; {t}." for k, (q, r, t) in enumerate(ROWS)))
def week(c):
    page(c, FULL, 2.5)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 5.98), STRUT + t, pos="right", size="small", color="muted", gap=0)
    for k, (question, read, task) in enumerate(ROWS):
        y = 5.42 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(WAY, 0.93), color=None)
        c.circle((0.65, y), 0.22, fill=WAY, color=None)
        c.text((0.65, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, (question, ", ".join(read), task.replace("kT", "$kT$")), strict=True):
            c.text((x, y), STRUT + t.replace("does K come", "does $K$ come"), pos="right", size="small", gap=0)
