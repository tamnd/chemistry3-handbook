"""P6, Chapter 12, fig:ups-pull-chain. The still pictures of the moving figure: twenty links under three pulls."""

from _p6_12 import ENERGY, FILL, FULL, GREY, MARK, SMALL, WAY, arrow, chance, exp, page, rect, start, words

from chb.figlib import figure


@figure("p6-12-pull-the-chain", size=(FULL, 3.2), kind="drawing",
        alt="Three chains of twenty links, one link under the other. Without a pull 10 links point right and the end is at the start. "
        "With 0.5 kT/b 15 point right, the end is 10 links to the right. With 1.5 kT/b 19 point right, the end is at 18.")
def f(c):
    page(c, FULL, 3.2)
    for i, (pull, s) in enumerate(((0.0, "no pull"), (0.5, "0.5 $kT/b$"), (1.5, "1.5 $kT/b$"))):
        n = round(20 / (1 + exp(-2 * pull)))
        start(4)
        order = [chance() for _ in range(20)]
        right = sorted(range(20), key=lambda j: order[j])[:n]
        x0 = (1.5, 4.3, 8.5)[i]
        a, h, x, y = 0.2, 0.2, x0, 6.4
        c.segment((x0, 2.1), (x0, 6.8), color=GREY, width=0.7, dash="dashed")
        c.circle((x, y), 0.09, fill="ink", color="ink", layer=MARK)
        for j in range(20):
            v = x + (a if j in right else -a)
            c.segment((x, y), (v, y), color=WAY if j in right else ENERGY, width=2.4)
            c.segment((v, y), (v, y - h), color=GREY, width=0.5)
            x, y = v, y - h
        c.circle((x, y), 0.09, fill="ink", color="ink", layer=MARK)
        assert abs((x - x0) / a - (2 * n - 20)) < 1e-6
        if pull:
            arrow(c, (x + 0.15, y), (x + 0.15 + 0.55 * pull, y), width=2.0)
        words(c, x0 - 0.3 if i else x0, 7.35, s, **({"pos": "right"} if i else {}))
        b = x0 - 0.9 if i == 0 else x0 - 0.3
        w = 2.2
        rect(c, b, 1.0, b + w * n / 20, 1.45, color=WAY, fill=WAY, k=0.6, layer=FILL)
        rect(c, b + w * n / 20, 1.0, b + w, 1.45, color=ENERGY, fill=ENERGY, k=0.85, layer=FILL)
        words(c, b + w * n / 40, 0.65, f"{n}", size=SMALL, color=WAY)
        words(c, b + w * (1 + n / 20) / 2, 0.65, f"{20 - n}", size=SMALL, color=ENERGY)
    words(c, 11.45, 1.22, "right : left", pos="right", size=SMALL, color=GREY)
