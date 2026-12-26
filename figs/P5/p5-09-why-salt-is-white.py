"""P5, Chapter 9, fig:cfl-salt. The first jump of salt and of two dyes on one axis of photon energies."""

from _p5_09 import CAROTENE, EV_NM, FULL, GREEN_A, GREY, MARK, W, figure, page, say, says, tint, visible

H = 2.3


@figure("p5-09-why-salt-is-white", size=(FULL, H), kind="energy-profile",
        alt="Three bars on one axis of photon energy from 0 to 9 eV. The jump of chlorophyll a needs 1.87 eV and the jump of beta-carotene 2.75 eV, and both end inside the coloured field from 1.8 to 3.1 eV. The jump of salt needs 8.5 eV and ends far to the right of the field.")
def draw(c):
    page(c, FULL, H)
    x0, s = 3.0, 1.1
    n = 60
    for k in range(n):
        a, b = 1.77 + 1.33 * k / n, 1.77 + 1.33 * (k + 1) / n
        c.polygon([(x0 + s * a, 1.35), (x0 + s * b + 0.01, 1.35), (x0 + s * b + 0.01, 5.0), (x0 + s * a, 5.0)], color=None, width=0, fill=tint(visible(EV_NM / ((a + b) / 2)), 0.6), layer=0)
    say(c, x0 + s * 2.43, 5.3, "visible light", pos="center")
    for y, name, e, col in ((4.35, "chlorophyll a", EV_NM / 662, GREEN_A), (3.25, "beta-carotene", EV_NM / 451, CAROTENE), (2.1, "salt", 8.5, GREY)):
        say(c, x0 - 0.2, y, name, pos="left")
        c.arrow((x0, y), (x0 + s * e, y), color=col, width=2.0)
        c.segment((x0 + s * e, y - 0.28), (x0 + s * e, y + 0.28), color="ink", width=1.4, layer=MARK)
        say(c, x0 + s * e + (0.15 if e < 5 else -0.05), y + (0.0 if e < 5 else 0.5), f"{e:.2f} eV" if e < 5 else "8.5 eV, light of 146 nm", pos="right" if e < 5 else "left")
    c.segment((x0, 1.35), (x0 + s * 9.2, 1.35), width=0.9)
    for k in range(10):
        c.segment((x0 + s * k, 1.35), (x0 + s * k, 1.25), width=0.8)
        say(c, x0 + s * k, 1.0, str(k), pos="center", size="footnotesize")
    say(c, x0, 0.4, "photon energy in eV", color="mutedtext")
    says(c, W - 0.3, 0.4, "measured")
