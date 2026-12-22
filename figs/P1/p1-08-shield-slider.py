"""P1, Chapter 8, fig:pul-shield-slider. The still twin of the moving figure: sodium and magnesium side by side."""

from _p1_08 import CLOUD, LEFT, PULL, PUSH, electron, nucleus, shells, slater, tint

from chb.figlib import FULL, figure

RADIUS = {1: 0.95, 2: 1.6, 3: 2.25}


def atom(c, x0, z, name):
    """The shells, the outer electron with what is left of the pull, and the row of protons under them."""
    deep, own, left = slater(z)
    x, y = x0 + 3.0, 3.3
    for n, k in reversed(shells(z)):
        c.circle((x, y), RADIUS[n], fill=tint(CLOUD, {1: 0.35, 2: 0.6, 3: 0.82}[n]), color="muted", width=0.5)
        c.text((x, y - RADIUS[n] + 0.29), str(k), size="footnotesize")
    nucleus(c, x, y, z, r=0.36)
    r = RADIUS[shells(z)[-1][0]]
    c.arrow((x + r, y), (x + r - 0.42 * left, y), color=LEFT, width=2.4)
    electron(c, x + r, y, r=0.17)
    c.text((x + r + 0.35, y), f"{left:.2f}", pos="right", color=LEFT)
    c.text((x, y + 2.45), name)
    k = 0.42
    for a, b, colour, tone in ((0, deep, PUSH, 0.35), (deep, deep + own, PUSH, 0.75), (deep + own, z, LEFT, 0.0)):
        if b > a:
            c.polygon([(x0 + k * a, 0), (x0 + k * b, 0), (x0 + k * b, 0.42), (x0 + k * a, 0.42)], fill=tint(colour, tone), color="none", width=0)
    for i in range(z + 1):
        c.segment((x0 + k * i, 0), (x0 + k * i, 0.42), color="ink", width=0.5)
    c.path([(x0, 0), (x0 + k * z, 0), (x0 + k * z, 0.42), (x0, 0.42)], closed=True, color="ink", width=0.6)
    c.text((x0 + k * deep / 2, 0), "hidden", pos="below", color=PUSH, size="footnotesize", gap=3)
    c.text((x0 + k * (z - left / 2), 0), "left", pos="below", color=LEFT, size="footnotesize", gap=3)


@figure("p1-08-shield-slider", size=(FULL, 3.0), kind="drawing",
        alt="Sodium and magnesium as shells around a nucleus, with the numbers of electrons 2, 8, 1 and 2, 8, 2. An arrow "
            "from the outer electron to the nucleus shows what is left of the pull: 2.20 for sodium and 2.85 for magnesium. "
            "Below each atom a row of 11 or 12 boxes, one for each proton, is coloured as hidden or left.")
def shield_slider(c):
    assert f"{slater(12)[2] - slater(11)[2]:.2f}" == "0.65"
    atom(c, 0.0, 11, "sodium")
    atom(c, 7.4, 12, "magnesium")
