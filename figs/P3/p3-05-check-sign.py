"""P3, Chapter 5, fig:low-check-sign. Three reactions, each before and after."""

from _p3_05 import page, words

from chb.figlib import FULL, figure, particles


def salt(c, x, y):
    """Three units of ammonium chloride in a small crystal."""
    for i in range(3):
        for j in range(2):
            particles.molecule(c, (x + 0.8 * i, y + 0.8 * j), "Cl-" if (i + j) % 2 else "NH4+", r=0.3 if (i + j) % 2 else 0.24)


@figure("p3-05-check-sign", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="Three reactions. A: a small crystal of ammonium chloride becomes three molecules of ammonia and three of hydrogen chloride in the gas. B: one molecule of nitrogen and three of hydrogen become two of ammonia. "
            "C: one of hydrogen and one of chlorine become two of hydrogen chloride.")
def three(c):
    page(c, FULL, 2.9)
    sides = (({}, {"NH3": 3, "HCl": 3}), ({"N2": 1, "H2": 3}, {"NH3": 2}), ({"H2": 1, "Cl2": 1}, {"HCl": 2}))
    for before, after in sides[1:]:
        assert particles.conserved(before, after) is not None
    for k, (before, after) in enumerate(sides):
        x = 0.35 + 4.45 * k
        words(c, x + 1.95, 7.0, "ABC"[k])
        u = particles.box(c, x, 4.0, x + 3.9, 6.55)
        if before:
            particles.fill(c, u, before, r=0.32, seed=3 + k)
        else:
            salt(c, x + 1.15, 4.85)
        c.arrow((x + 1.95, 3.85), (x + 1.95, 3.15), color="ink", width=1.5)
        v = particles.box(c, x, 0.4, x + 3.9, 2.95)
        particles.fill(c, v, after, r=0.32, seed=5 + k)
