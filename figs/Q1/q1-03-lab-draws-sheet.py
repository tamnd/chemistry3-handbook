"""Q1, Chapter 3, fig:ope-lab-draws-sheet. The sheet of the lab: 20 strips under the cloud of level 2, with the hundred numbers shared out."""

from _q1_03 import GREY, INK, SQUARE, W95, cloud, math, page, square, text

from chb.figlib import figure

H = 2.35
G = lambda u: u - math.sin(4 * math.pi * u) / (4 * math.pi)
CHANCE = [100 * (G((i + 1) / 20) - G(i / 20)) for i in range(20)]
assert [f"{p:.1f}" for p in CHANCE[:10]] == ["0.3", "2.1", "5.0", "7.9", "9.7", "9.7", "7.9", "5.0", "2.1", "0.3"]
SHARE = [0, 2, 5, 8, 10, 10, 8, 5, 2, 0] * 2
assert sum(SHARE) == 100 and all(abs(a - b) < 0.5 for a, b in zip(SHARE, CHANCE))
CROSSES = {4: 2, 6: 1, 13: 1, 14: 2, 17: 1}                       # some throws, as an example


@figure("q1-03-lab-draws-sheet", size=(W95, H), kind="drawing",
        alt="A strip of paper with twenty columns, numbered 1 to 20. Over it stands the cloud of level 2 with two hills. Under each column stand its first and its last number, one over the other, from 00 to 99. The columns 1, 10, "
            "11 and 20 have none. A few crosses stand in the columns, one on the other.")
def sheet(c):
    page(c, W95, H)
    x0, w = 0.35, 0.605
    x1 = x0 + 20 * w
    base = 2.2
    cloud(c, square(2), x0, x1, base, 1.55, width=1.3, k=0.9)
    for i in range(21):
        c.segment((x0 + i * w, 0.75), (x0 + i * w, 5.4), color=GREY, width=0.45)
    for y in (0.75, 1.65, base, 5.4):
        c.segment((x0, y), (x1, y), color=INK if y == base else GREY, width=0.9 if y == base else 0.45)
    at = 0
    for i, n in enumerate(SHARE):
        x = x0 + (i + 0.5) * w
        text(c, x, 1.92, str(i + 1), SQUARE, gap=0)
        if n:
            text(c, x, 1.4, f"{at:02d}", INK, gap=0)
            text(c, x, 1.0, f"{at + n - 1:02d}", INK, gap=0)
        else:
            c.segment((x - 0.1, 1.2), (x + 0.1, 1.2), color=GREY, width=0.8)
        at += n
        for k in range(CROSSES.get(i + 1, 0)):
            y = base + 0.32 + 0.55 * k
            for s in (1, -1):
                c.segment((x - 0.15, y - 0.15 * s), (x + 0.15, y + 0.15 * s), color=INK, width=1.3)
    text(c, 6.4, 0.32, "purple: strip; black: its first and its last number", INK)
