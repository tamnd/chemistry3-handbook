"""P1, Chapter 14, fig:sti-water-ladder. From the electrons of an oxygen atom to the boiling point of water, step by step."""

from _p1_14 import PULL

from chb.figlib import FULL, figure, tint

STEPS = ("oxygen: 6 outer electrons, 2 are missing", "2 bonds to hydrogen, 2 lone pairs", "4 groups in a tetrahedron, a bent molecule",
         "polar bonds that do not cancel: 1.85 D", "2 hydrogens to give, 2 lone pairs to take", "2 hydrogen bonds for each molecule",
         "boils at 100 °C and not near −93 °C")


@figure("p1-14-water-ladder", size=(FULL, 2.9), kind="drawing",
        alt="Seven steps that go up from left to right. Oxygen lacks two electrons. It has two bonds and two lone pairs. The "
            "molecule is bent. It is a dipole of 1.85 debye. It has two hydrogens to give and two lone pairs to take. There "
            "are two hydrogen bonds for each molecule. Water boils at 100 degrees Celsius and not near minus 93.")
def water_ladder(c):
    c.fixed = 1.0                                       # one unit is 1 cm
    for k, words in enumerate(STEPS):
        x, y = 0.9 * k, 0.92 * k
        c.rounded_rect(x, y, x + 7.4, y + 0.7, 0.12, fill=tint(PULL, 0.9 - 0.06 * k), width=0.8)
        c.text((x + 3.7, y + 0.35), words, pos="center")
        if k:
            c.arrow((x + 0.5, y - 0.22), (x + 0.5, y), width=1.0)
    c.view(0, 13.0, -0.1, 6.4)
