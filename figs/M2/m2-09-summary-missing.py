"""The chapter in six small pictures."""

from _m2_vac import *


@figure("m2-09-summary-missing", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Six panels. Fault: a small layer with an empty place. Sign: V with the lower index Na and a dash. Balance: places, mass, charge, each with a hook. Share: a curve with its lowest point beside zero. Dirt: a calcium ion beside an empty place. Colour: an electron in an empty place, and a yellow cube.")
def summary(c):
    page(c, FULL, 3.3)
    X, Y = (2.3, 6.8, 11.3), (6.1, 2.1)
    for x in (4.55, 9.05):
        c.segment((x, 0.3), (x, 8.2), color="#D5D9DE", width=0.8)
    c.segment((0.3, 4.2), (13.3, 4.2), color="#D5D9DE", width=0.8)
    for (x, y), t in zip([(a, b) for b in Y for a in X], ("a fault", "its sign", "three balances", "never zero", "dirt brings more", "and a colour"), strict=True):
        words(c, x, y - 1.55, t, colour="mutedtext")
    s = 0.62
    layer(c, X[0] - 2 * s, Y[0] - 1.5 * s + 0.35, 5, 4, s, faults={(2, 2): None})
    c.text((X[1], Y[0] + 0.3), r"$\mathrm{V_{Na}^{\prime}}$", size="Huge")
    for k, t in enumerate(("places", "mass", "charge")):
        words(c, X[2] - 0.2, Y[0] + 1.05 - 0.75 * k, t, "left")
        hook(c, X[2] + 0.5, Y[0] + 1.05 - 0.75 * k, 0.17)
    at = plot(c, X[0] - 1.5, Y[1] - 0.85, 3.0, 2.3, (0, 12), (-90, 30), [], [], grid=False)
    c.path([at(11 * (k / 60) ** 2, (cost(11e-6 * (k / 60) ** 2) - gain(11e-6 * (k / 60) ** 2, 1000)) * 1000) for k in range(61)], color=TEAL, width=2.2)
    c.circle(at(share(1000, 0) * 1e6, (cost(share(1000, 0)) - gain(share(1000, 0), 1000)) * 1000), 0.1, fill="ink", color="ink")
    layer(c, X[1] - 2 * s, Y[1] - 1.5 * s + 0.35, 5, 4, s, faults={(1, 1): "Ca2+", (3, 1): None})
    layer(c, X[2] - 1.75, Y[1] - 0.45, 3, 3, s, faults={(1, 1): "Na+"} , skip=((1, 1),), swap=True)
    empty(c, X[2] - 1.75 + s, Y[1] - 0.45 + s, "Cl-", s)
    electron(c, X[2] - 1.75 + s, Y[1] - 0.45 + s, 0.13)
    salt_cube(c, X[2] + 0.45, Y[1] - 0.5, 1.05, "#CA8A04", 0.5)
