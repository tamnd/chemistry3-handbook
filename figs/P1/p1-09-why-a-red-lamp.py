"""P1, Chapter 9, fig:bon-why-a-red-lamp. What an LED takes from the three volts of two cells, and what is left."""

from _p1_09 import MARK, tint

from chb.figlib import WIDE, figure

CELLS = 3.0
HC = 1239.84198                                        # eV nm, exact constants of the SI
ROWS = (("red LED", 630, "#C8202B", 1.97), ("white LED", 450, "#2F62C8", 2.76))      # its light in nm, and eV as in the text


@figure("p1-09-why-a-red-lamp", size=(WIDE, 1.55), kind="graph",
        alt="Two bars of equal length for the 3 volts of two cells. The red LED takes 1.97 V, and 1.03 V are left for the "
            "water. The white LED takes 2.76 V, and only 0.24 V are left.")
def why_a_red_lamp(c):
    c.aspect = "auto"
    c.view(-0.75, 3.35, -0.75, 2.3)
    for k, (name, nm, colour, takes) in enumerate(ROWS):
        assert round(HC / nm, 2) == takes
        y = 1.35 - 1.0 * k
        c.polygon([(0, y), (takes, y), (takes, y + 0.6), (0, y + 0.6)], fill=tint(colour, 0.6), color="ink", width=0.7)
        c.polygon([(takes, y), (CELLS, y), (CELLS, y + 0.6), (takes, y + 0.6)], fill=tint(MARK, 0.85), color="ink", width=0.7)
        c.text((-0.06, y + 0.3), name, pos="left", gap=1)
        c.text((takes / 2, y + 0.3), f"takes {takes:.2f} V", pos="center")
        left = CELLS - takes
        if left > 0.5:
            c.text(((takes + CELLS) / 2, y + 0.3), f"{left:.2f} V left", pos="center")
        else:
            c.text((CELLS + 0.04, y + 0.3), f"{left:.2f} V", pos="right", gap=1)
    c.segment((0, 0.1), (CELLS, 0.1), width=0.8)
    for v in range(4):
        c.segment((v, 0.1), (v, 0.0), width=0.8)
        c.text((v, 0.0), f"{v} V", pos="below", gap=2)
