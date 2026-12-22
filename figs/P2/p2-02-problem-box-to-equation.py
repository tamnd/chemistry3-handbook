"""P2, Chapter 2, fig:sol-exr-box-to-equation. For a problem: the particles after two solutions were mixed."""

from _p2_02_prob import box, charge, disc, spread

from chb.figlib import FULL, figure

FREE = {"Ba^2+": 2, "Cl-": 10, "K+": 6}
SOLID = {"Ba^2+": 3, "SO4^2-": 3}
assert charge(FREE) == 0 and charge(SOLID) == 0
WORDS = (("Ba^2+", "barium"), ("SO4^2-", "sulfate"), ("K+", "potassium"), ("Cl-", "chloride"))


@figure("p2-02-problem-box-to-equation", size=(FULL, 2.35), kind="particles",
        alt="A box of water. On its floor lies a block of three barium and three sulfate ions. In the water two barium, "
            "ten chloride and six potassium ions are apart.")
def box_to_equation(c):
    box(c, 0, 0, 17.0, 8.6)
    spread(c, FREE, 0.1, 2.5, 16.9, 8.5, 12, gap=0.3)
    for i in range(3):
        for j in range(2):
            disc(c, (7.3 + 1.14 * i, 0.68 + 1.14 * j), "Ba^2+" if (i + j) % 2 else "SO4^2-")
    for y, (n, words) in zip((7.4, 5.4, 3.4, 1.4), WORDS, strict=True):
        disc(c, (18.6, y), n)
        c.text((19.6, y), words, pos="right", gap=0)
    c.view(-0.2, 27.0, -0.2, 8.8)
