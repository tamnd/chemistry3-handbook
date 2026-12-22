"""F2, Chapter 13, fig:was-summary-map. The way of a bottle through a laboratory: order, store, use, collect, hand over."""

from _f2_13 import BLUE, beaker, waste
from _f2_13_store import GOOD, SOLVENT, STEEL, bottle, tint, tray, words

from chb.figlib import FULL, figure

STEPS = ((["order"], ["Do I need it?", "How little", "is enough?"]), (["store"], ["Who stands", "beside it?", "Which date?"]), (["use"], ["What is left", "after each", "step?"]),
         (["collect"], ["Which bottle?", "Is its list", "complete?"]), (["hand over"], ["Who fetches", "it, and on", "which day?"]))


@figure("f2-13-summary-cradle-to-bin", size=(FULL, 2.75), kind="map",
        alt="Five boxes in a row, joined by arrows. Order: a sheet with a line for the waste. Do I need it, how little is enough? Store: two bottles in a tray. Who stands beside it, which date? Use: a beaker. What is left after each step? "
            "Collect: a closed waste bottle with a label. Which bottle, is its list complete? Hand over: a lorry. Who fetches it, and on which day? A long arrow goes back from the end to the first box: ask this before you order.")
def cradle(c):
    c.view(0, 13.4, 0, 6.0)
    for i, (head, ask) in enumerate(STEPS):
        x = 1.24 + 2.73 * i
        c.rounded_rect(x - 1.16, 1.15, x + 1.16, 5.75, 0.1, fill=tint(STEEL, 0.94), color=STEEL, width=1.0)
        words(c, x, 5.4, head, color=GOOD)
        words(c, x, 2.35, ask, size="scriptsize")
        if i < 4:
            c.arrow((x + 1.18, 3.75), (x + 1.55, 3.75), color=STEEL, width=1.6)
    y = 2.95
    # order: a sheet, the waste line is the full one
    c.rounded_rect(0.72, y, 1.76, 4.9, 0.04, fill="white", width=1.0)
    for k in range(4):
        c.segment((0.86, 4.62 - 0.27 * k), (1.62, 4.62 - 0.27 * k), color="light", width=0.9)
    c.rounded_rect(0.82, 3.08, 1.66, 3.5, 0.03, fill=tint(GOOD, 0.8), color=GOOD, width=0.9)
    words(c, 1.24, 3.29, "waste", size="tiny", color=GOOD)
    # store
    x = 3.97
    tray(c, x - 0.95, x + 0.95, y)
    bottle(c, x - 0.45, y + 0.05, (), SOLVENT, w=0.72, h=1.6)
    bottle(c, x + 0.45, y + 0.05, (), SOLVENT, w=0.72, h=1.6)
    for s in (-0.45, 0.45):
        c.rounded_rect(x + s - 0.27, y + 0.38, x + s + 0.27, y + 0.82, 0.03, fill="white", color=SOLVENT, width=0.8)
    # use
    beaker(c, 6.7, y, w=1.2, h=1.35, level=0.5, colour=BLUE)
    # collect
    waste(c, 9.43, y, w=1.2, h=1.85, level=0.5, colour=BLUE, label="copper", size="tiny")
    # hand over: a lorry with a bottle
    x = 12.16
    c.rounded_rect(x - 0.95, y + 0.28, x + 0.35, y + 1.45, 0.04, fill="white", color=STEEL, width=1.2)
    c.path([(x + 0.4, y + 0.28), (x + 0.4, y + 1.05), (x + 0.72, y + 1.05), (x + 0.95, y + 0.68), (x + 0.95, y + 0.28)], closed=True, fill=tint(STEEL, 0.6), color=STEEL, width=1.2)
    waste(c, x - 0.3, y + 0.33, w=0.62, h=0.95, level=0.7, colour=BLUE, line=False)
    for u in (-0.6, 0.62):
        c.circle((x + u, y + 0.2), 0.2, fill="white", color="ink", width=1.6)
    c.path([(12.16, 1.1), (12.16, 0.5), (1.24, 0.5)], color=GOOD, width=1.6)
    c.arrow((1.24, 0.5), (1.24, 1.12), color=GOOD, width=1.6)
    c.rounded_rect(4.0, 0.2, 9.4, 0.8, 0.04, fill="white", color=None)
    words(c, 6.7, 0.5, "ask the last question before the first step", color=GOOD)
