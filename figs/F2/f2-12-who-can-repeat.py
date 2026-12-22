"""F2, Chapter 12, fig:nbk-repeat. Three pages with more and more details, and the people who can repeat the work from each."""

from _f2_12 import ASK, INK, OK, RULE, page, said
from _f2_12_readers import COUNT, READERS, can

from chb.figlib import FULL, figure

STATES = [3, 8, 12]
HIGH = 5.4


@figure("f2-12-who-can-repeat", size=(FULL, HIGH / 2.54), kind="graph",
        alt="Three pages with 3, 8 and 12 details. " + " ".join(f"With {n} details {COUNT[n]} of 5 people can repeat the work: " + ", ".join(READERS[r][0] for r in range(5) if can(r, n)) + "." for n in STATES))
def who_can_repeat(c):
    c.view(0, 13.46, 0, HIGH)
    for j, n in enumerate(STATES):
        x0 = 0.05 + 4.6 * j
        page(c, x0, 0.75, x0 + 1.15, HIGH - 0.05, step=99)
        for i in range(12):
            y = HIGH - 0.35 - 0.34 * i
            c.segment((x0 + 0.2, y), (x0 + 0.2 + (0.75 if i % 3 else 0.6), y), color=INK if i < n else RULE, width=1.5 if i < n else 0.6)
        said(c, x0 + 0.75, 0.38, f"{n} details", pos="center")
        for r, (name, _) in enumerate(READERS):
            y, yes = HIGH - 0.5 - 0.82 * r, can(r, n)
            c.circle((x0 + 1.5, y), 0.14, fill=OK if yes else "white", color=OK if yes else ASK, width=1.0)
            said(c, x0 + 1.72, y, name, color="ink" if yes else "mutedtext")
        said(c, x0 + 1.4, 0.95, r"\textbf{" + str(COUNT[n]) + "} of 5 can", color=OK)
