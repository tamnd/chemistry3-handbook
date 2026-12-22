"""P2, Chapter 4, fig:why-problem-fridge. The heat flows of the best possible fridge, with widths to scale."""

from _p2_04 import SURR, WATER, WORK_FRIDGE

from chb.figlib import WIDE, figure, tint

K = 1.5 / 100                                          # units of the canvas for each kJ


def flow(c, x0, x1, lo, high, colour):
    """An arrow to the right whose body has the height `high`."""
    mid, tip = lo + high / 2, 0.55
    c.polygon([(x0, lo), (x1 - tip, lo), (x1 - tip, lo - 0.3), (x1, mid), (x1 - tip, lo + high + 0.3), (x1 - tip, lo + high),
               (x0, lo + high)], fill=tint(colour, 0.5), color=colour, width=0.8)


@figure("p2-04-problem-fridge", size=(WIDE, 2.2), kind="drawing",
        alt="Left, the inside of the fridge at 4 degrees. A wide arrow with 100 kilojoules goes to the machine in the middle. A thin "
            "arrow of work comes to the machine from below. A wide arrow goes on to the kitchen at 20 degrees.")
def problem_fridge(c):
    c.view(-0.2, 12.2, -1.6, 4.3)
    c.rounded_rect(0, 0, 2.9, 4.0, 0.2, color=WATER, fill=tint(WATER, 0.85), width=1.0)
    c.rounded_rect(9.1, 0, 12.0, 4.0, 0.2, color=SURR, fill=tint(SURR, 0.88), width=1.0)
    c.circle((6.0, 2.0), 0.95, color="ink", fill="white")
    flow(c, 2.9, 5.0, 2.0 - 50 * K, 100 * K, WATER)
    flow(c, 7.0, 9.1, 2.0 - 50 * K, (100 + WORK_FRIDGE) * K, SURR)
    w = WORK_FRIDGE * K / 2
    c.polygon([(6 - w, -0.75), (6 + w, -0.75), (6 + w, 0.55), (6 + 0.2, 0.55), (6, 1.0), (6 - 0.2, 0.55), (6 - w, 0.55)], fill="ink", color="ink",
              width=0.6)
    c.text((6.0, 2.0), "machine", pos="center")
    c.text((3.75, 2.0), "100 kJ", pos="center")
    c.text((1.45, 3.3), "inside", pos="center")
    c.text((1.45, 0.7), "4 °C", pos="center")
    c.text((10.55, 3.3), "kitchen", pos="center")
    c.text((10.55, 0.7), "20 °C", pos="center")
    c.text((6.0, -1.15), "work of the motor", pos="center")
