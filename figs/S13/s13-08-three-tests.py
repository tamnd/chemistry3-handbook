"""S13, Chapter 8, fig:men-three-tests. Three tests for a metal, each with a metal and a non-metal."""

from _s13 import METAL, NONMETAL, page

from chb.figlib import FULL, figure, tint

STEEL, YELLOW = "#CBD5E1", "#EAB308"


def lamp(c, x, y, on):
    if on:
        for a in ((-0.55, 0.0), (-0.4, 0.4), (0.0, 0.58), (0.4, 0.4), (0.55, 0.0)):
            c.segment((x + 0.62 * a[0], y + 0.62 * a[1]), (x + a[0], y + a[1]), color="#CA8A04", width=1.1)
    c.circle((x, y), 0.26, color="ink", width=1.0, fill="#FDE047" if on else "white")
    for s in (1, -1):
        c.segment((x - 0.18, y - 0.18 * s), (x + 0.18, y + 0.18 * s), color="ink", width=0.7)


@figure("s13-08-three-tests", size=(FULL, 2.7), kind="apparatus",
        alt="Three tests in three fields. First: a bright piece throws light back, a dull piece does not. Second: a strip of metal "
            "bends, a stick of sulfur breaks in two. Third: a lamp shines when a metal is in the circuit, and stays dark with a "
            "non-metal.")
def tests(c):
    page(c, FULL, 2.7)
    names = ("Does it shine?", "Does it bend?", "Does it conduct?")
    for k, name in enumerate(names):
        x = 0.15 + 4.43 * k
        c.rounded_rect(x, 0.2, x + 4.3, 6.65, 0.1, color="light", width=0.8)
        c.text((x + 2.15, 6.15), rf"\textbf{{{name}}}")
        c.text((x + 1.1, 0.65), "metal", color=METAL)
        c.text((x + 3.15, 0.65), "non-metal", color=NONMETAL)
        c.segment((x + 2.12, 1.1), (x + 2.12, 5.7), color="light", width=0.6)
    # shine: light comes down and goes back, or goes back in all directions and weakly
    for x, good in ((1.25, True), (3.35, False)):
        c.path([(x - 0.8, 1.7), (x + 0.8, 1.7), (x + 0.8, 2.5), (x - 0.8, 2.5)], closed=True, color="ink", width=0.9, fill=STEEL if good else tint(YELLOW, 0.4))
        c.arrow((x - 0.75, 4.9), (x - 0.05, 2.62), color="#CA8A04", width=1.6)
        if good:
            c.arrow((x + 0.05, 2.62), (x + 0.75, 4.9), color="#CA8A04", width=1.6)
            c.segment((x - 0.5, 2.3), (x + 0.1, 2.3), color="white", width=1.6)
        else:
            for u, v in ((0.1, 0.9), (0.5, 0.75), (0.75, 0.4)):
                c.arrow((x + 0.1 * u, 2.65), (x + u, 2.65 + v), color="#CA8A04", width=0.6)
    # bend
    x = 4.58 + 1.1
    top = [(x - 0.8 + 0.1 * i, 2.3 + 1.5 * ((i - 8) / 8) ** 2) for i in range(17)]
    c.path(top + [(u, v - 0.3) for u, v in reversed(top)], closed=True, color="ink", width=0.9, fill=STEEL)
    x = 4.58 + 3.15
    for s in (1, -1):
        c.path([(x + s * 0.85, 3.45), (x + s * 0.17, 2.55), (x + s * 0.02, 2.62), (x + s * 0.08, 2.4), (x + s * 0.02, 2.2), (x + s * 0.24, 2.08), (x + s * 1.0, 3.1)], closed=True,
               color="ink", width=0.9, fill=tint(YELLOW, 0.4))
    for x in (4.58 + 1.1, 4.58 + 3.15):
        for s in (1, -1):
            c.arrow((x + s * 0.85, 5.0), (x + s * 0.85, 4.1), color="muted", width=1.2)
    # conduct
    for x, on in ((9.01 + 1.1, True), (9.01 + 3.2, False)):
        c.path([(x - 0.45, 1.75), (x - 0.75, 1.75), (x - 0.75, 4.7), (x - 0.26, 4.7)], color="ink", width=1.0)
        c.path([(x + 0.45, 1.75), (x + 0.75, 1.75), (x + 0.75, 4.7), (x + 0.26, 4.7)], color="ink", width=1.0)
        c.path([(x - 0.45, 1.5), (x + 0.45, 1.5), (x + 0.45, 2.0), (x - 0.45, 2.0)], closed=True, color="ink", width=0.9, fill=STEEL if on else tint(YELLOW, 0.4))
        lamp(c, x, 4.7, on)
        c.path([(x - 0.93, 3.0), (x - 0.57, 3.0), (x - 0.57, 3.7), (x - 0.93, 3.7)], closed=True, color="ink", width=0.9, fill="#475569")
        c.path([(x - 0.83, 3.7), (x - 0.67, 3.7), (x - 0.67, 3.82), (x - 0.83, 3.82)], closed=True, color="ink", width=0.6, fill="#475569")
