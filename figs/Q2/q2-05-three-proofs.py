"""Q2, Chapter 5, fig:sad-proofs. Three proofs for one pass: the list, the arrows, the two ways down."""
from _q2_05 import BAD, FULL, GOOD, STRUT, card, figure, lines, math, np, page, umbrella


def tick(c, x, y, color):
    c.circle((x, y), 0.36, color=color, width=1.6)
    c.path([(x - 0.17, y + 0.0), (x - 0.04, y - 0.15), (x + 0.19, y + 0.16)], color=color, width=2.2)


@figure("q2-05-three-proofs", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three cards. The first shows a list of waves with one number in red that has the letter i. The second shows flat ammonia with an arrow on each atom, up at the nitrogen and down at the hydrogens. The third shows a hill with a way down to both sides, and an umbrella and its mirror image in the two valleys.")
def views(c):
    page(c, FULL, 2.6)
    for i, words in enumerate((("one letter i,", "all slopes zero"), ("the right atoms", "move"), ("both ways end where", "they should"))):
        x = 0.25 + 4.45 * i
        card(c, x, 0.25, x + 4.1, 6.3, color="muted")
        lines(c, x + 2.05, 1.4, *words)
        tick(c, x + 3.6, 5.8, GOOD)
        c.text((x + 0.45, 5.8), STRUT + str(i + 1), gap=0)
    for j in range(5):
        y = 5.2 - 0.62 * j
        c.segment((1.0, y), (2.5, y), color=BAD if j == 0 else "muted", width=3.4 if j == 0 else 2.2)
        if j == 0:
            c.text((2.75, y), STRUT + "i", pos="right", gap=0, color=BAD)
    umbrella(c, (6.75, 4.1), h=0.01, scale=0.0125, arrows=1.2, tilt=24)
    t = np.linspace(-1, 1, 80)
    x0, y0 = 11.2, 2.75
    c.path([(x0 + 1.3 * u, y0 + 1.75 * (1 - u * u) ** 2) for u in t], color="ink", width=2.2)
    for s in (1, -1):
        w = [(x0 + 1.3 * s * u, y0 + 0.22 + 1.75 * (1 - u * u) ** 2) for u in np.linspace(0.12, 0.72, 20)]
        c.path(w[:-1], color=BAD, width=1.8)
        c.arrow(w[-3], w[-1], color=BAD, width=1.8)
        umbrella(c, (x0 + 1.25 * s, y0 - 0.52), h=38 * s, scale=0.0055, rn=0.17, rh=0.13, turn=0)
    assert math.isclose((1 - 0) ** 2, 1)
