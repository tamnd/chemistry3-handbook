"""S13, Chapter 3, fig:zed-guess-electrons. Two pictures of the helium nucleus with the same charge and the same mass."""

from _s13 import electron, nucleus, page, proton

from chb.figlib import FULL, figure


@figure("s13-03-guess-electrons-inside", size=(FULL, 1.85), kind="particles",
        alt=("Two nuclei of helium. The left one, the guess of the 1920s, has four protons and two electrons inside. The right one "
             "has two protons and two neutrons. Under both stands: charge plus 2, mass 4."))
def guess(c):
    page(c, FULL, 1.85)
    for x, title, sums in ((3.5, "the guess: 4 protons, 2 electrons", "4 − 2 = +2"), (10.0, "today: 2 protons, 2 neutrons", "+2")):
        c.text((x, 4.3), title, pos="center")
        c.circle((x, 2.6), 1.15, color="muted", width=0.6, dash="dashed")
        c.text((x, 1.05), f"charge {sums}", pos="center", size="footnotesize")
        c.text((x, 0.5), "mass about 4", pos="center", size="footnotesize")
    for dx, dy in ((-0.45, 0.45), (0.45, 0.45), (-0.45, -0.45), (0.45, -0.45)):
        proton(c, 3.5 + dx, 2.6 + dy, 0.33)
    electron(c, 3.5, 2.6, 0.17)
    electron(c, 3.5, 3.4, 0.17)
    nucleus(c, 10.0, 2.6, 2, 2, 0.33)
