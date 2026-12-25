"""M1, Chapter 10: summary chance steps control."""

from _m1_10 import ONE, THREE, TWO, chance, graph, page, pairs, poisson, words

from chb.figlib import FULL, figure


H = 2.0


@figure("m1-10-summary-chance-steps-control", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three graphs of the share of the chains against the length from 0 to 300 units, each with a dashed line at the mean of 100. Ended by chance: a slope that falls from the first unit on. Joined in "
            "pairs: a broad hill. Equal age: a narrow hill at 100, four times as high as the scale of the others.")
def three_crowds(c):
    page(c, FULL, H)
    for k, (share, what, d, most) in enumerate(((chance, "ended by chance", "1.99", 0.011), (pairs, "joined in pairs", "1.49", 0.011), (poisson, "equal age", "1.01", 0.044))):
        x0 = 0.75 + 4.4 * k
        f = graph(c, (0, 300), (0, most), (x0, 1.2, x0 + 3.6, 4.0), (0, 100, 200, 300), (), "length in units" if k == 1 else "", "", up=0.12)
        c.segment(f(100, 0), f(100, most), color="muted", width=1.0, dash="dashed")
        c.path([f(j, share(j, 100)) for j in range(1, 301)], color=(TWO, THREE, ONE)[k], width=1.9)
        words(c, x0 + 1.8, 4.6, what, (TWO, THREE, ONE)[k])
        words(c, x0 + 3.4, 3.4, f"Đ {d}", "mutedtext", "left")
