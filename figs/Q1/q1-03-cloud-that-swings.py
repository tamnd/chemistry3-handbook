"""Q1, Chapter 3, fig:ope-cloud-that-swings, the still picture of interactive/cloud-that-swings: five moments of one swing."""

from _q1_03 import INK, SQUARE, SWING, W95, cloud, hard, math, middle, np, page, swing, text

from chb.figlib import figure

H = 1.75
WAY = [middle(2 * math.pi * k / 4) for k in range(5)]
assert [f"{m:.3f}" for m in WAY] == ["0.320", "0.500", "0.680", "0.500", "0.320"]
us = np.linspace(0, 0.5, 20001)
g = swing(0)
assert round(100 * sum(g(u) for u in us) * (us[1] - us[0])) == 92


@figure("q1-03-cloud-that-swings", size=(W95, H), kind="graph",
        alt="Five boxes with a cloud. At the start the cloud is a high hill in the left half. At 0.92 fs it is spread over the whole box. At 1.83 fs it is a high hill in the right half. At 2.75 fs it is spread again, and at "
            "3.67 fs it is back in the left half. A mark under each box shows the average place, which goes from 0.320 to 0.680 nm and back.")
def swings(c):
    page(c, W95, H)
    for i, m in enumerate(WAY):
        x0 = 0.32 + 2.54 * i
        x1 = x0 + 2.05
        text(c, (x0 + x1) / 2, 4.05, f"{SWING * i / 4:.2f} fs" if i else "start", INK)
        hard(c, x0, x1, 1.2, 3.65, w=0.1)
        cloud(c, swing(2 * math.pi * i / 4), x0, x1, 1.2, 0.68)
        x = x0 + (x1 - x0) * m
        c.path([(x, 1.14), (x - 0.13, 0.88), (x + 0.13, 0.88)], closed=True, color=INK, fill=INK, width=0.5)
        text(c, (x0 + x1) / 2, 0.45, f"{m:.3f} nm", SQUARE)
