"""T1, Chapter 11, Section 1. The ammonia loop with the scissors at stream 2, 3, 5 or 7, and what each cut makes you guess."""

from _t1 import page, words
from _t1_02 import card
from _t1_05 import S, loop
from _t1_11 import RED, scissors

from chb.figlib import FULL, figure

H = 3.15
SIGN = {"N2": "N₂", "H2": "H₂", "Ar": "Ar", "NH3": "NH₃"}
COUNT = {n: [SIGN[k] for k in SIGN if S[n].get(k)] for n in (2, 3, 5, 7)}
assert [len(v) for v in COUNT.values()] == [3, 4, 3, 3]


@figure("t1-11-four-places-to-cut", size=(FULL, H), kind="drawing",
        alt="Four panels with the same loop of mix, react, part and split. The scissors stand at stream 2 before the reactor, at stream 3 behind it, at stream 5 behind the box that parts, and at stream 7, the recycle. To guess: N2, H2, Ar, three numbers, at the streams 2, 5 and 7. N2, H2, Ar and NH3, four numbers, at stream 3.")
def way(c):
    page(c, FULL, H)
    for k, (n, subs) in enumerate(COUNT.items()):
        x0, y0 = 0.1 + 6.7 * (k % 2), 4.05 - 3.95 * (k // 2)
        card(c, x0, y0, x0 + 6.55, y0 + 3.8)
        y = y0 + 1.85
        ways = loop(c, y, up=1.05, down=0.45, x={"in": x0 + 0.15, "mix": x0 + 0.95, "react": x0 + 2.35, "part": x0 + 4.05, "split": x0 + 5.45, "out": x0 + 6.4},
                    numbers=(), names=False, w=0.95, h=0.7, thin=True)
        a, b = ways[n][0], ways[n][1]
        if n == 7:
            scissors(c, x0 + 3.2, y + 1.05, -90, 0.9)
        else:
            scissors(c, (a[0] + b[0]) / 2, y, 90, 0.9)
        words(c, x0 + 0.3, y0 + 3.45, f"stream {n}", pos="right", gap=0, colour=RED)
        words(c, x0 + 0.3, y0 + 0.42, ", ".join(subs), pos="right", gap=0)
        words(c, x0 + 6.25, y0 + 0.42, f"{len(subs)} numbers", pos="left", gap=0, colour=RED)
