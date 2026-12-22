"""P2, Chapter 2, fig:sol-ans-potassium-sulfate. The answer to a problem: four units of potassium sulfate in water."""

from _p2_02_prob import box, charge, disc, spread

from chb.figlib import FULL, figure

FREE = {"K+": 8, "SO4^2-": 4}
assert charge(FREE) == 0


@figure("p2-02-answer-potassium-sulfate", size=(FULL, 1.8), kind="particles",
        alt="A box of water with eight potassium ions, one plus each, and four sulfate ions, two minus signs each. No two "
            "of them belong together.")
def potassium_sulfate(c):
    box(c, 0, 0, 13.0, 6.2)
    spread(c, FREE, 0.1, 0.1, 12.9, 6.1, 8, gap=0.4)
    for y, n, words in ((4.4, "K+", "potassium ion, 8 of them"), (2.0, "SO4^2-", "sulfate ion, 4 of them")):
        disc(c, (14.8, y), n)
        c.text((15.8, y), words, pos="right", gap=0)
    c.view(-0.2, 26.5, -0.2, 6.4)
