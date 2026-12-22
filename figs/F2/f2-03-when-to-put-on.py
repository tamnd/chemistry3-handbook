"""F2, Chapter 3, fig:eha-when-to-put-on. An invented hour at the bench: the splash marks are not only in the minutes that look dangerous."""

from _f2_03 import GLASS, GOOD, LIQUID, STEEL, drop

from chb.figlib import FULL, figure, tint

MINE = [(0, 10, "weigh"), (10, 20, "dissolve"), (20, 32, "warm up"), (32, 42, "wait"), (42, 50, "write"), (50, 60, "wash up")]
OTHERS = [(0, 14, "read"), (14, 26, "dilute"), (26, 40, "write"), (40, 54, "transfer"), (54, 60, "tidy")]
MARKS = [(16, 1), (27, 1), (56, 1), (21, 0), (47, 0)]
assert len(MARKS) == 5 and sum(m for _, m in MARKS) == 3


@figure("f2-03-when-to-put-on", size=(FULL, 2.0), kind="drawing",
        alt="A line of 60 minutes with two rows of bars. The upper row is one person: weigh, dissolve, warm up, wait, write, wash up. It has three splash marks, at "
            "dissolve, at warm up and at wash up. The lower row is the neighbour: read, dilute, write, transfer, tidy. It has two marks, at dilute and at transfer, "
            "and these fall into the first person's minutes of warming up and of writing. A long bar below shows the goggles on from 0 to 60 minutes.")
def when(c):
    c.view(0, 13.4, 0, 5.0)
    k, x0 = 11.4 / 60, 1.85
    for y, row, who, colour in ((3.1, MINE, "you", GLASS), (1.75, OTHERS, "neighbour", STEEL)):
        c.text((x0 - 0.12, y + 0.35), who, pos="left", gap=0)
        for a, b, words in row:
            c.rounded_rect(x0 + k * a + 0.03, y, x0 + k * b - 0.03, y + 0.7, 0.08, fill=tint(colour, 0.8), color=colour, width=0.7)
            c.text((x0 + k * (a + b) / 2, y + 0.33), words, size="small", gap=0)
    for t, mine in MARKS:
        drop(c, (x0 + k * t, 4.1 if mine else 2.68), 0.13)
    c.rounded_rect(x0, 0.95, x0 + 60 * k, 1.4, 0.1, fill=tint(GOOD, 0.6), color=GOOD, width=0.8)
    c.text((x0 + 30 * k, 1.16), "goggles on", size="small", gap=0)
    c.segment((x0, 0.62), (x0 + 60 * k, 0.62), width=0.8)
    for t in range(0, 61, 10):
        c.segment((x0 + k * t, 0.54), (x0 + k * t, 0.7), width=0.8)
        c.text((x0 + k * t, 0.5), str(t) + (" min" if t == 60 else ""), pos="below", gap=2)
