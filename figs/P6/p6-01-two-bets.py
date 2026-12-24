"""P6, Chapter 1, fig:thr-two-bets. The chances of 10 and of 1000 coins over the share of heads, with the part that wins."""

from _p6_01 import FILL, FULL, GREY, MANY, chance, many_bar, page, pl, rect, words

from chb.figlib import figure


@figure("p6-01-two-bets", size=(FULL, 2.55), kind="graph",
        alt="Two graphs over the share of heads from 0 to 100 percent. Left, 10 coins: eleven wide bars, and only "
            "the middle bar, exactly five heads, wins with 0.246. Right, 1000 coins: a needle at 50 percent, and "
            "nearly all of it lies between 45 and 55 percent and wins with 0.9986.")
def f(c):
    page(c, FULL, 2.55)
    win = sum(chance(1000, k) for k in range(450, 551))
    assert round(chance(10, 5), 3) == 0.246 and round(win, 4) == 0.9986 and round(1 / (1 - win), -1) == 720
    for i, (n, top, tick) in enumerate(((10, 0.28, 0.1), (1000, 0.028, 0.01))):
        f = pl.Frame(c, (-6, 106), (0, top), box=(1.1 + 6.7 * i, 1.35, 6.0 + 6.7 * i, 5.1))
        f.axes("", "", xticks=(0, 25, 50, 75, 100), yticks=(0, tick, 2 * tick), over=0.2)
        words(c, 3.55 + 6.7 * i, 6.0, f"{n} coins")
        words(c, 3.55 + 6.7 * i, 0.35, "share of heads / \\%")
        for k in range(n + 1):
            h = chance(n, k)
            if h < top / 400:
                continue
            w = 90 / n
            (x0, y0), (x1, y1) = f(100 * k / n - w / 2, 0), f(100 * k / n + w / 2, h)
            won = k == 5 if n == 10 else 450 <= k <= 550
            if n == 10:
                many_bar(c, x0, y0, x1, y1, won=won)
            else:
                rect(c, x0, y0, x1, y1, color=None, fill=MANY, k=0.25 if won else 0.7, layer=FILL)
    words(c, 0.75, 5.5, "chance", color=GREY)
    words(c, 7.45, 5.5, "chance", color=GREY)
    words(c, 4.05, 4.75, "wins: 0.246", pos="right", color=MANY)
    words(c, 10.8, 4.75, "wins: 0.9986", pos="right", color=MANY)
