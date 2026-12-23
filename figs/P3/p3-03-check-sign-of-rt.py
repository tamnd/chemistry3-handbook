"""P3, Chapter 3, fig:tab-check-sign. Two reactions under a free lid. The lid after the reaction is not drawn: it is the question."""

from _p3_03 import GREY, STOCK, grey, page, rect, tint, words

from chb.figlib import FULL, figure, particles

W0 = 2.2


def walls(c, x, y):
    c.path([(x, y + 3.6), (x, y), (x + W0, y), (x + W0, y + 3.6)], color="ink", width=1.4)


def lid(c, x, y):
    rect(c, x + 0.03, y, x + W0 - 0.03, y + 0.24, tint(GREY, 0.45), "ink", 0.8)


@figure("p3-03-check-sign-of-rt", size=(FULL, 2.25), aspect="auto", kind="particles",
        alt="Reaction A: a liquid of four molecules of hydrogen peroxide under a lid, and after it four molecules of water with two of oxygen as a gas. "
            "Reaction B: a gas of two nitrogen and six hydrogen molecules under a lid, and after it four molecules of ammonia. The later place of the lid is a question.")
def check(c):
    page(c, FULL, 2.25)
    y, r = 1.0, 0.19
    left = {"H2O2": 4}
    shape = {"H2O2": (("O", 0, 0), ("O", 0.86, 0), ("H", -0.45, 0.5), ("H", 1.31, -0.5))}
    right = {"H2O": 4, "O2": 2}
    assert particles.total(left) == particles.total(right)
    b1, b2 = {"N2": 2, "H2": 6}, {"NH3": 4}
    assert particles.total(b1) == particles.total(b2)
    for x, name in ((0.35, "A"), (7.35, "B")):
        words(c, x + 0.15, 5.2, name, STOCK, size="large")
        c.arrow((x + W0 + 0.15, y + 1.4), (x + W0 + 1.05, y + 1.4), color="ink", width=1.4)
        grey(c, x + W0 / 2, 0.55, "before")
        grey(c, x + 1.2 + 1.5 * W0, 0.55, "after")
    x = 0.35
    walls(c, x, y)
    for dx, dy, turn in ((0.58, 0.36, 28), (1.62, 0.38, -150), (0.6, 0.98, 205), (1.6, 1.0, 20)):
        particles.molecule(c, (x + dx, y + dy), "H2O2", r=r, turn=turn, shapes=shape)
    lid(c, x, y + 1.36)
    x += W0 + 1.2
    walls(c, x, y)
    particles.fill(c, particles.Vessel((x + 0.05, y + 0.02, x + W0 - 0.05, y + 1.45)), {"H2O": 4}, r=r, state="liquid", seed=2)
    particles.fill(c, particles.Vessel((x + 0.1, y + 1.35, x + W0 - 0.1, y + 3.2)), {"O2": 2}, r=r, seed=4)
    words(c, x + W0 / 2, y + 3.75, "lid?", STOCK)
    x = 7.35
    walls(c, x, y)
    particles.fill(c, particles.Vessel((x + 0.1, y + 0.1, x + W0 - 0.1, y + 2.7)), b1, r=r, seed=8)
    lid(c, x, y + 2.8)
    x += W0 + 1.2
    walls(c, x, y)
    for dx, dy, turn in ((0.52, 0.45, 10), (1.6, 0.62, 45), (0.68, 1.4, 80), (1.66, 1.62, -20)):
        particles.molecule(c, (x + dx, y + dy), "NH3", r=r, turn=turn)
    words(c, x + W0 / 2, y + 3.75, "lid?", STOCK)
