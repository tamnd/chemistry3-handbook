"""O2, Chapter 12, fig:amn-error-plus. A wrong arrow from an ion without a pair, and the right one from the pair of ammonia."""

from _o2_12 import PROTON, RIGHT, WRONG, bent, bond, charge, cross, hook, mole, molecules, page, panel, state, words

from chb.figlib import FULL, figure

H = 2.35
M = molecules.mechanism("mechanisms/ammonia-and-1-bromobutane.yaml")


@figure("o2-12-error-ammonium-attacks", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left with a cross: the ammonium ion with four N-H bonds and a plus, and a red arrow from its nitrogen atom to the carbon atom beside bromine in 1-bromobutane. Right with a hook: ammonia with its "
            "lone pair, an arrow from the pair to this carbon atom, and an arrow from the C-Br bond to bromine.")
def error_plus(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.8, 6.6, 5.85, WRONG, 0.96)
    panel(c, 6.86, 0.8, 13.36, 5.85, RIGHT, 0.96)
    x, y = 1.45, 3.7
    words(c, x, y, r"$\mathrm{N}$", PROTON)
    for u in ((0, 1), (0, -1), (-1, 0), (1, 0)):
        bond(c, (x, y), (x + 0.68 * u[0], y + 0.68 * u[1]), cut=(0.22, 0.0))
        words(c, x + 0.86 * u[0], y + 0.86 * u[1], r"$\mathrm{H}$")
    charge(c, x + 0.38, y + 0.38, "+", PROTON, 0.15)
    d = mole(c, "1-bromobutane", 4.65, 2.7, 0.75, color="ink")
    n = max((k for k in range(1, 6)), key=lambda k: d.atom(k)[0])
    near = sorted((k for k in range(1, 6)), key=lambda k: -d.atom(k)[0])[1]
    assert n != near
    p = d.atom(near)
    bent(c, (x + 0.15, y + 0.55), (p[0], p[1] + 0.12), 0.85, WRONG, width=1.6)
    d, at = state(c, M, 1, 7.6, 3.3, bond=0.9)
    cross(c, 3.35, 0.4, 0.2)
    hook(c, 10.1, 0.4, 0.22)
    words(c, 3.35, 5.35, "no pair", WRONG)
    words(c, 10.1, 5.35, "a pair", RIGHT)
