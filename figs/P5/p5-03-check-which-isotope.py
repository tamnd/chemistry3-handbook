"""P5, Chapter 3, fig:rgd-check-isotope. An invented straight molecule of three atoms with its middle of mass, for the check question."""

from _p5_03 import FULL, GREY, figure, page, say, says, tint

H = 1.5
ATOMS = (("X", -150, "#9A3412"), ("Y", 6, "#1D4ED8"), ("Z", 95, "#15803D"))
PM = 1 / 25


@figure("p5-03-check-which-isotope", size=(FULL, H), kind="structure",
        alt="Three atoms X, Y and Z in a row. X is 150 picometres to the left of the middle of mass, Y is 6 picometres to the right of it and Z 95 picometres to the right.")
def draw(c):
    page(c, FULL, H)
    mid, y = 7.4, 2.25
    c.segment((mid - 150 * PM, y), (mid + 95 * PM, y), color=GREY, width=3)
    for k, (name, z, colour) in enumerate(ATOMS):
        x = mid + z * PM
        c.circle((x, y), 0.34, color="ink", width=0.8, fill=tint(colour, 0.7))
        say(c, x, y, name, pos="center", size="normalsize")
        c.segment((x, y - 0.4), (x, 1.05 if k != 1 else y - 0.4), color="light", width=0.8)
    c.segment((mid, 0.9), (mid, 3.2), color="ink", width=1.1, dash="dashed")
    say(c, mid, 3.45, "middle of mass", pos="center", color="mutedtext")
    for z in (-150, 95):
        c.arrow((mid, 1.15), (mid + z * PM, 1.15), color="ink", width=0.9, both=True)
        say(c, mid + z * PM / 2, 0.8, f"{abs(z)} pm", pos="center")
    say(c, mid + 6 * PM + 0.42, y + 0.45, "6 pm")
    says(c, 0.1, 0.3, "invented molecule", pos="right")
