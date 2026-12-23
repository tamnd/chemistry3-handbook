"""E1, Chapter 10, fig:glu-lab-coins-table. The page for the numbers of the lab."""

from _e1_10 import page, tint, words

from chb.figlib import BACK, FULL, figure

ROWS = (("thin", "after 1 hour"), ("thick", "after 1 hour"), ("thin", "the next day"), ("thick", "the next day"), ("water only", "the next day"))
COLS = ((0.1, 2.7, "the layer"), (2.7, 5.4, "tested"), (5.4, 8.1, "it opened at"), (8.1, 13.45, "what the joint looks like"))


@figure("e1-10-lab-coins-table", size=(FULL, 2.2), kind="drawing",
        alt="An empty table with four columns: the layer, tested, it opened at, what the joint looks like. The five rows are: thin after 1 hour, thick after 1 hour, thin the next day, thick the next day, "
            "water only the next day. The third column has a line and the word coins, the last one is empty.")
def coins(c):
    page(c, FULL, 2.2)
    top, h = 5.3, 0.78
    c.path([(0.1, top - h), (13.45, top - h), (13.45, top), (0.1, top)], closed=True, color=None, fill=tint("#0369A1", 0.88), layer=BACK)
    for k in range(7):
        c.segment((0.1, top - h * k), (13.45, top - h * k), color="ink", width=1.0 if k < 2 or k == 6 else 0.5)
    for x0, x1, t in COLS:
        c.segment((x0, top), (x0, top - 6 * h), color="ink", width=0.7)
        words(c, x0 + 0.2, top - h / 2, t, pos="right", gap=0)
    c.segment((13.45, top), (13.45, top - 6 * h), color="ink", width=0.7)
    for k, (layer, when) in enumerate(ROWS):
        y = top - h * (k + 1.5)
        words(c, 0.3, y, layer, pos="right", gap=0)
        words(c, 2.9, y, when, pos="right", gap=0)
        c.segment((5.6, y - 0.15), (6.75, y - 0.15), color="muted", width=0.8)
        words(c, 6.9, y, "coins", pos="right", gap=0)
