"""P6, Chapter 6, fig:oph-cool. The still picture of the moving figure: the levels at 50 K, in two gases."""

from _p6_06 import ENERGY, EVEN, FULL, GREY, ODD, SMALL, STORE, even, level, odd, page, rect, share, words

from chb.figlib import figure

T = 50


@figure("p6-06-cool-it-slowly", size=(FULL, 3.2), kind="energy-profile",
        alt="Two panels at 50 kelvin with bars on the levels J = 0 to 3. Cooled fast: 25 percent on J = 0 and 75 percent on J = 1. After a "
            "long rest: 77 percent on J = 0 and 23 percent on J = 1. The levels 2 and 3 are empty in both.")
def f(c):
    page(c, FULL, 3.2)
    y0, k = 1.35, 0.42
    for x, name, p in ((1.3, "cooled fast: it stays", 0.25), (8.2, "after a long rest", share(T))):
        words(c, x + 1.9, 7.55, name, color=STORE)
        for j in range(4):
            y = y0 + k * j * (j + 1)
            color = ODD if j % 2 else EVEN
            v = (1 - p) * level(j, T) / odd(T)[0] if j % 2 else p * level(j, T) / even(T)[0]
            c.segment((x, y), (x + 4.2, y), color=GREY, width=0.6)
            c.segment((x, y - 0.12), (x, y + 0.12), color=color, width=1.4)
            if v > 0.004:
                rect(c, x, y, x + 4.2 * v, y + 0.5, color=color, fill=color, k=0.45 if j % 2 else 0.8, width=0.9)
            words(c, x - 0.15, y + 0.05, f"$J={j}$", pos="left", color=color)
            words(c, x + 4.2 * v + 0.15, y + 0.27, f"{100 * v:.0f} \\%", pos="right", size=SMALL, color=color)
    assert round(100 * share(T)) == 77
    words(c, 6.75, 0.45, f"$T = {T}$ K. Length of a bar: share of all molecules.", size=SMALL, color=ENERGY)
