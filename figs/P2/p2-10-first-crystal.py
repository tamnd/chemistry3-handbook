"""P2, Chapter 10, fig:sto-first-crystal. The hill in front of the first crystal, without help and on a grain of dust."""

from _p2_10 import MARK, STONE_LINE, block, disc, tint

from chb.figlib import FULL, figure

HELP = 0.3                                    # the share of the hill that a grain leaves: chosen for the drawing


def hill(n, help_=1.0):
    """The energy of a crystal of n ions, with the top of the hill without help at (1, 1). The ions at the surface cost
    energy, with n to the power 2/3, and all ions together give energy, with n."""
    x = n / help_
    return help_ * (3 * x ** (2 / 3) - 2 * x)


for f in (1.0, HELP):
    assert abs(hill(f, f) - f) < 1e-12 and hill(0.9 * f, f) < f > hill(1.1 * f, f)
assert hill(3.3) > 0 > hill(3.4)
X, Y = 5.2, 4.2                               # units of the page for one unit of n and of energy


@figure("p2-10-first-crystal", size=(FULL, 3.1), kind="drawing",
        alt="A curve of the energy against the number of ions in the crystal goes up a hill, over the top and down. Few ions "
            "stand at the foot, a small crystal of six ions at the top, a large one at the end on the right. A lower dashed "
            "curve for a crystal on a grain of dust has only a small hill.")
def first_crystal(c):
    x0, y0 = 1.0, 2.6
    c.arrow((x0, 0.2), (x0, 9.4), width=0.9)
    c.arrow((x0, y0), (26.2, y0), width=0.9)
    c.text((x0 + 0.3, 9.3), "energy", pos="right", gap=0)
    c.text((26.2, y0 - 0.7), "ions in the crystal", pos="left", gap=0)
    end = {1.0: 3.75, HELP: 1.45}
    for f, dash in ((1.0, None), (HELP, "dashed")):
        pts = [(x0 + X * end[f] * k / 90, y0 + Y * hill(end[f] * k / 90, f)) for k in range(91)]
        c.path(pts, color="ink" if f == 1 else MARK, width=1.8, **({"dash": dash} if dash else {}))
    for k, (dx, dy) in enumerate(((0.8, 3.0), (2.0, 4.0), (1.0, 4.9))):
        disc(c, (x0 + dx, y0 + dy + 0.6), "Ca^2+" if k != 1 else "CO3^2-", 0.8)
    top = (x0 + X, y0 + Y)
    block(c, top[0] - 1.0, top[1] + 0.7, 3, 2, step=1.0, scale=0.8)
    block(c, x0 + 3.65 * X, y0 + 1.1, 6, 4, step=1.0, scale=0.8)
    c.text((x0 + 2 * X, y0 + Y * hill(2) + 1.0), "without help", pos="right", gap=0)
    c.path([(3.9, 0.35), (4.3, 0.95), (5.5, 1.1), (6.7, 0.95), (7.2, 0.35)], closed=True, color=STONE_LINE, width=0.8, fill=tint(STONE_LINE, 0.4))
    block(c, 4.55, 1.5, 3, 1, step=0.95, scale=0.75)
    c.text((7.7, 0.75), "on a grain of dust", pos="right", gap=0, color=MARK)
