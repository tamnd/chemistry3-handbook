"""E1, Chapter 3, fig:tee-drinks. The pH of ten drinks, as two studies measured them."""

from _e1 import page, tint
from _e1_03 import ACID, STRUT

from chb.figlib import BACK, FULL, figure

ZIMMER = (("cola", 2.47), ("light cola", 2.59), ("lemon-lime soda", 2.68), ("apple juice", 3.38), ("energy drink", 3.38), ("fruit water", 3.63), ("orange juice", 3.87))
SATO = (("sports drink", 3.3), ("yoghurt drink", 3.9), ("barley tea", 6.1))
DRINKS = sorted(((p, n, k) for k, d in ((0, ZIMMER), (1, SATO)) for n, p in d))
assert len(DRINKS) == 10


@figure("e1-03-ph-of-ten-drinks", size=(FULL, 2.9), kind="graph",
        alt="Ten drinks on a line of pH from 2 to 7. Cola, light cola and soda lie near 2.5, a sports drink, apple juice and an energy drink near 3.3, fruit water, orange juice and "
            "a yoghurt drink between 3.6 and 3.9, and barley tea at 6.1. A grey band lies from 5.0 to 5.7.")
def drinks(c):
    page(c, FULL, 2.9)
    X = lambda p: 3.4 + 1.85 * (p - 2)
    c.path([(X(5.0), 0.85), (X(5.7), 0.85), (X(5.7), 6.9), (X(5.0), 6.9)], closed=True, color=None, fill=tint("#6B7280", 0.78), layer=BACK)
    for t in range(2, 8):
        c.path([(X(t), 0.85), (X(t), 6.9)], color="light", width=0.5, layer=BACK)
        c.text((X(t), 0.55), STRUT + str(t))
    c.segment((X(2), 0.85), (X(7), 0.85), color="ink", width=0.8)
    c.text((X(4.5), 0.13), STRUT + "pH")
    for i, (p, n, k) in enumerate(DRINKS):
        y = 6.6 - 0.59 * i
        c.text((3.15, y), STRUT + n, pos="left", gap=0)
        c.segment((X(2), y), (X(p), y), color="light", width=0.8)
        c.circle((X(p), y), 0.12, color=ACID, fill=ACID if k == 0 else "white", width=1.2)
        c.text((X(p) + 0.22, y), STRUT + (f"{p:.2f}" if k == 0 else f"{p:.1f}"), pos="right", gap=0)
