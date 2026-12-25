"""M1, Chapter 8, fig:cei-heat-until. Ten units and one living end at five temperatures."""

from _m1_08 import FULL, W, bead, chain, closed, figure, free, left, page, panel, spots, words

T = (25, 200, 300, 350, 395)
FREE = [round(10 * left(t)) for t in T]
assert FREE == [0, 0, 1, 4, 9]


@figure("m1-08-heat-until-it-lets-go", size=(FULL, 2.05), kind="particles",
        alt="Five tall panels at 25, 200, 300, 350 and 395 degrees Celsius. In the first two a chain of ten units stands whole. At 300 degrees one unit is free, at 350 degrees four, and at 395 degrees nine.")
def f(c):
    page(c, FULL, 2.05)
    wide = (W - 0.1) / 5
    for k, (t, n) in enumerate(zip(T, FREE, strict=True)):
        x0 = 0.05 + k * wide
        panel(c, x0 + 0.05, 0.75, x0 + wide - 0.05, 4.55)
        words(c, x0 + wide / 2, 4.85, f"{t} °C")
        a = [(x0 + 0.55 + 0.1 * (-1) ** j, 1.08 + 0.34 * j) for j in range(10 - n)]
        chain(c, a, r=0.13)
        bead(c, a[-1], "*", 0.11)
        if len(a) > 1:
            closed(c, a[0], 0.14)
        for p in spots(n, (x0 + 1.1, 1.05, x0 + wide - 0.3, 4.25), 5 + k, 0.45):
            free(c, p, 0.13)
        words(c, x0 + wide / 2, 0.38, f"{n} free" if n else "none free", "mutedtext")
