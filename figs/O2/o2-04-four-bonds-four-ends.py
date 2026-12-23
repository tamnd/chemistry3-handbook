"""O2, Chapter 4, fig:gri-four-bonds. Four bonds of carbon, and the difference of the electronegativities as a bar to one side or to the other."""

from _o2 import POOR, RICH, page, tint
from _o2_04 import GREY, say, sign

from chb.figlib import FULL, elements, figure

H = 2.35
C = 2.55                                     # Pauling values as the table of PubChem gives them
PARTNERS = (("O", 3.44), ("Cl", 3.16), ("Mg", 1.31), ("Li", 0.98))
UNIT = 2.35                                  # cm for a difference of 1


@figure("o2-04-four-bonds-four-ends", size=(FULL, H), kind="drawing",
        alt="Four rows with a bond of carbon each: to oxygen, chlorine, magnesium and lithium. Beside each bond a bar starts at a line in the middle. The bars of oxygen, 0.89, "
            "and of chlorine, 0.61, go to the left, where the partner pulls more and carbon is poor, with a plus. The bars of magnesium, 1.24, and of lithium, 1.57, go to the "
            "right, where carbon pulls more and is rich, with a minus.")
def four_bonds(c):
    page(c, FULL, H)
    zero = 7.6
    say(c, zero - 0.25, 5.55, "the partner pulls more", "mutedtext", "left")
    say(c, zero + 0.25, 5.55, "carbon pulls more", "mutedtext", "right")
    for k, (partner, value) in enumerate(PARTNERS):
        y = 4.55 - 1.15 * k
        more = C - value
        rich = more > 0
        c.segment((1.35, y), (2.5, y), color="ink", width=1.1)
        c.label((1.1, y), r"\mathrm{C}", pos="center", color="ink")
        c.label((2.8, y), rf"\mathrm{{{partner}}}", pos="center", color=elements.word_colour(partner))
        sign(c, (1.1, y + 0.36), rich)
        sign(c, (2.8, y + 0.36), not rich)
        colour = RICH if rich else POOR
        x0, x1 = sorted((zero, zero + UNIT * more))
        c.polygon([(x0, y - 0.24), (x1, y - 0.24), (x1, y + 0.24), (x0, y + 0.24)], color=colour, width=0.8, fill=tint(colour, 0.6))
        say(c, x1 + 0.12 if rich else x0 - 0.12, y, f"{abs(more):.2f}", "ink", "right" if rich else "left")
        say(c, 13.2, y, "carbon is rich" if rich else "carbon is poor", colour, "left")
    c.segment((zero, 0.5), (zero, 5.2), color=GREY, width=1.0)
