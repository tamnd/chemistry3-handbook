"""F1, Chapter 6, fig:var-water-two-steps. The bottle solved in two steps: first the water grows, then it is pressed back."""

from _f1_06 import CLOSED, HOLD_P, HOLD_T, RHO_T, WATER

from chb.figlib import FULL, figure, tint

GROWN = 1000 * RHO_T[25] / RHO_T[35]
assert round(GROWN, 1) == 1003.0 and round(CLOSED[35], 1) == 69.8
STEPS = ((1.5, 3.0, "25 °C", "1 bar", "1000.0 mL"), (7.0, 3.6, "35 °C", "1 bar", "1003.0 mL"), (12.5, 3.0, "35 °C", "70 bar", "1000.0 mL"))


@figure("f1-06-water-two-steps", size=(FULL, 2.5), kind="drawing",
        alt="Three cylinders with water under a piston. The first has 25 degrees Celsius, 1 bar and 1000.0 millilitres. An arrow with "
            "the pressure held leads to the second: 35 degrees, 1 bar and 1003.0 millilitres, the piston is higher. An arrow with the "
            "temperature held leads to the third: 35 degrees, 70 bar and 1000.0 millilitres, the piston is pushed down to its old "
            "height.")
def water_two_steps(c):
    for x, h, t, bar, volume in STEPS:
        c.polygon([(x - 1, 0), (x + 1, 0), (x + 1, h), (x - 1, h)], fill=tint(WATER, 0.4), color="none", width=0)
        c.path([(x - 1, 4.4), (x - 1, 0), (x + 1, 0), (x + 1, 4.4)], width=1.0)
        c.polygon([(x - 0.97, h), (x + 0.97, h), (x + 0.97, h + 0.3), (x - 0.97, h + 0.3)], fill="muted", color="ink", width=0.6)
        c.text((x, 1.9), t, pos="center")
        c.text((x, 1.2), bar, pos="center")
        c.text((x, -0.4), volume, pos="center")
    c.segment((0.1, 3.0), (13.9, 3.0), color="muted", width=0.7, dash="dashed")
    c.arrow((12.5, 5.0), (12.5, 3.4), color=HOLD_T, width=2.6)
    for x, color, first, second in ((4.25, HOLD_P, "warmer", "$p$ held"), (9.75, HOLD_T, "pressed", "$T$ held")):
        c.arrow((x - 1.2, 1.55), (x + 1.2, 1.55), color=color, width=2.0)
        c.text((x, 1.95), first, pos="center", color=color)
        c.text((x, 1.1), second, pos="center", color=color)
