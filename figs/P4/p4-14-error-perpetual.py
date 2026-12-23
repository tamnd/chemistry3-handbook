"""P4, Chapter 14, fig:osc-error-perpetual. The swing looks the same, and the fuel gauge does not."""

from _p4_14 import FULL, HIDDEN, USED, card, closed, column, frame, page, tint, trace

from chb.figlib import figure

RUN = closed(120)
X = column(RUN, 2)
TOPS = [RUN[i] for i in range(1, len(RUN) - 1) if X[i - 1] < X[i] >= X[i + 1]]
PICK = [(n, TOPS[n - 1]) for n in (2, 5, 9)]
assert [f"{r[1]:.2f}" for _, r in PICK] == ["0.83", "0.54", "0.26"]


@figure("p4-14-error-perpetual", size=(FULL, 2.2), kind="drawing",
        alt="Three cards for the rounds 2, 5 and 9 of the closed vessel. Each has a small wave of the hidden substance and a gauge of the fuel. The wave "
            "is lower and longer in the last card. The gauge stands at 83 percent, then at 54 and then at 26.")
def gauge(c):
    page(c, FULL, 2.2)
    for i, (n, row) in enumerate(PICK):
        x = 0.1 + 4.5 * i
        card(c, x, 0.15, x + 4.25, 5.4, "muted")
        c.text((x + 2.1, 5.0), f"round {n}", pos="center")
        f = frame(c, (-7, 7), (0, 0.03), (x + 0.35, 1.5, x + 2.6, 4.2))
        f.axes("", "\\mathrm{X}", "", "", xticks=(), yticks=(), over=0.1)
        part = [r for r in RUN if abs(r[0] - row[0]) <= 7]
        trace(c, f, [r[0] - row[0] for r in part], [r[2] for r in part], color=HIDDEN, width=1.4)
        c.path([(x + 3.1, 1.5), (x + 3.8, 1.5), (x + 3.8, 1.5 + 2.7 * row[1]), (x + 3.1, 1.5 + 2.7 * row[1])], closed=True, color=None,
               fill=tint(USED, 0.35))
        c.path([(x + 3.1, 1.5), (x + 3.8, 1.5), (x + 3.8, 4.2), (x + 3.1, 4.2)], closed=True, width=0.9, color=USED)
        c.text((x + 2.1, 0.65), f"fuel: {100 * row[1]:.0f} percent", pos="center", color=USED)
