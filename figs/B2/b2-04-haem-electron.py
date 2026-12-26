"""B2, Chapter 4, fig:nad-haem. The haem of the blood binds oxygen, the haem of a cytochrome takes an electron."""

from _b2_04 import ELECTRON, GREY, IRON, OXYGEN, ball, electron, page, say
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-04-haem-electron", size=(FULL, H), kind="drawing",
        alt="Two flat rings seen from the side, each with an orange iron atom in its middle and a line to the protein below. Left, two red balls, a "
            "molecule of oxygen, sit on the iron, which stays Fe two plus. A double arrow shows that they come and go. Right, a line to the protein "
            "also goes up from the iron, so both sides are closed. A blue dot comes and goes, and the iron changes between Fe three plus and Fe two "
            "plus.")
def draw(c):
    page(c, FULL, H)
    for x, name in ((3.3, "haem in the blood"), (10.1, "haem in a cytochrome")):
        c.polygon([(x - 1.9, 3.3), (x - 0.9, 2.7), (x + 1.9, 2.7), (x + 0.9, 3.3)], fill="#FECACA", color="#B91C1C", width=1.4)
        c.segment((x, 2.75), (x, 1.75), color=GREY, width=1.6)
        ball(c, x, 3.0, IRON, 0.3)
        say(c, x, 1.45, "protein", color="mutedtext")
        say(c, x, 0.55, name)
    x = 3.3
    c.segment((x, 3.3), (x, 3.8), color=GREY, width=1.6)
    ball(c, x, 4.05, OXYGEN, 0.27)
    ball(c, x + 0.42, 4.4, OXYGEN, 0.27)
    c.arrow((x + 0.95, 4.75), (x + 1.75, 5.35), both=True, width=1.1)
    say(c, x + 1.95, 5.65, r"$\mathrm{O_2}$ comes and goes", "center")
    say(c, x - 0.45, 3.75, r"$\mathrm{Fe^{2+}}$, always", "left")
    x = 10.1
    c.segment((x, 3.3), (x, 4.2), color=GREY, width=1.6)
    say(c, x, 4.5, "protein", color="mutedtext")
    electron(c, x + 2.65, 4.35, 0.13)
    c.arrow((x + 0.45, 3.35), (x + 2.4, 4.2), both=True, color=ELECTRON, width=1.1)
    say(c, x + 2.1, 4.75, "an electron", color=ELECTRON)
    say(c, x - 0.45, 3.75, r"$\mathrm{Fe^{3+}}$ or $\mathrm{Fe^{2+}}$", "left")
