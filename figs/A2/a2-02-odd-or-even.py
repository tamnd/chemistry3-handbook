"""A2, Chapter 2, fig:mas-odd-or-even. An odd and an even molecular ion with their small neighbours, computed."""

from _a2_02 import FULL, GREY, STRUT, figure, mass, page, pattern, tex


@figure("a2-02-odd-or-even", size=(FULL, 2.45), aspect="auto", kind="spectrum",
        alt="Two computed groups of bars. Left: 185 with 100 and 186 with 13.5 percent, for C12H11NO with one nitrogen atom, an odd "
            "number. Right: 166 with 100 and 167 with 10.0 percent, for C9H10O3 with no nitrogen atom, an even number.")
def odd_or_even(c):
    page(c, FULL, 2.45)
    for k, (f, m, a, b) in enumerate((("C12H11NO", 185, "185 is odd", "one nitrogen atom"), ("C9H10O3", 166, "166 is even", "no nitrogen atom"))):
        x0 = 0.4 + 6.8 * k
        p = [(at, h) for at, h in pattern(f).items() if h > 0.5]
        s = mass(c, (x0, x0 + 5.7, 1.2, 5.6), p, m - 3, m + 5, range(m - 2, m + 5), width=4.0, mark=False)
        s.name(m + 1, p[1][1] / 100, f"{p[1][1]:.1f}\\,\\%")
        x = s.x(m) + 0.45
        c.text((x, 5.35), STRUT + a, pos="right", gap=0, color="accent")
        c.text((x, 4.8), STRUT + b, pos="right", gap=0)
        c.text((x, 4.1), STRUT + tex(f), pos="right", gap=0)
    c.segment((6.65, 0.3), (6.65, 6.0), color=GREY, width=0.4)
