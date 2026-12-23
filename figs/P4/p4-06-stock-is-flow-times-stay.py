"""P4, Chapter 6, fig:nev-stock-is-flow-times-stay. One flow, three times of stay, three stocks."""

from _p4_06 import FULL, HIDDEN, card, page

from chb.figlib import figure

FLOW = 2                                               # in each minute
PANELS = ((0.5, "0.5 min"), (2, "2 min"), (5, "5 min"))
assert [FLOW * s for s, _ in PANELS] == [1, 4, 10]


@figure("p4-06-stock-is-flow-times-stay", size=(FULL, 1.95), kind="drawing",
        alt="Three boxes, each with an arrow in and an arrow out marked 2 per minute. The first has a stay of 0.5 minutes and one dot in it, the second 2 "
            "minutes and four dots, the third 5 minutes and ten dots.")
def stock(c):
    page(c, FULL, 1.95)
    for i, (stay, words) in enumerate(PANELS):
        x = 1.0 + 4.45 * i
        card(c, x, 1.35, x + 2.55, 3.55, color="ink")
        n = round(FLOW * stay)
        cols = min(n, 5) if n != 4 else 2
        for k in range(n):
            row, col = divmod(k, cols)
            rows = (n + cols - 1) // cols
            c.circle((x + 1.275 + (col - (cols - 1) / 2) * 0.46, 2.45 + ((rows - 1) / 2 - row) * 0.6), 0.16, n=36, color=HIDDEN, width=0.7, fill=HIDDEN)
        c.arrow((x - 0.85, 2.45), (x - 0.06, 2.45), width=1.3)
        c.arrow((x + 2.61, 2.45), (x + 3.4, 2.45), width=1.3)
        c.text((x + 1.275, 4.35), "2 in a minute", pos="center", color="muted")
        c.text((x + 1.275, 3.85), "stay: " + words, pos="center")
        c.label((x + 1.275, 0.85), f"2 \\times {stay:g} = {n}", pos="center", color=HIDDEN)
    c.text((6.73, 0.3), "flow times stay is the number that is there", pos="center", color="muted")
