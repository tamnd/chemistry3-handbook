"""F1, Chapter 4, fig:slo-chain-rule. Three scales: the clock, the angle, and the sugar that is left. The slopes multiply."""

from _f1_04 import END, OTHER, SLOPE, SUGAR, THIRD, TURN, turn

from chb.figlib import WIDE, figure

ALL = TURN[0] - END                                    # degrees, for all the sugar
PER_MIN = -0.17                                        # degrees per minute at 60 min, from the text
SHARE = 100 / ALL                                      # percent of the sugar for one degree
A0 = turn(60)[1]
LEFT = (A0 - END) / ALL * 100
assert round(ALL, 2) == 65.29 and round(SHARE, 2) == 1.53 and round(PER_MIN * SHARE, 2) == -0.26 and round(LEFT, 1) == 83.2


@figure("f1-04-chain-rule", size=(WIDE, 2.5), kind="drawing",
        alt="Three upright scales side by side, joined by lines. The first is the time, and it goes on by 1 minute from 60 to 61. "
            "The second is the angle, which falls by 0.17 degrees. The third is the sugar that is left, which falls by "
            "0.26 percent. Between the scales stand the two slopes, minus 0.17 degrees per minute and 1.53 percent per "
            "degree.")
def chain_rule(c):
    top, low = 4.4, 0.9
    for x, name, a, b, colour in ((0, "time", "60 min", "61 min", OTHER), (5.0, "angle", "35.75°", "35.58°", SUGAR),
                                  (10.0, "sugar left", rf"{LEFT:.1f} \%", rf"{LEFT + PER_MIN * SHARE:.1f} \%", THIRD)):
        c.path([(x, 5.0), (x, 0.3)], color=colour, width=1.4, arrow="->")
        c.points([(x, top), (x, low)], color=colour, r=2.4)
        c.text((x, 5.5), name, pos="center", color=colour)
        side = "left" if x < 9 else "right"
        c.text((x, top), a, pos=side, gap=5) if x != 5.0 else c.text((x, top), a, pos="above right", gap=3)
        c.text((x, low), b, pos=side, gap=5) if x != 5.0 else c.text((x, low), b, pos="below right", gap=3)
    for x in (0, 5.0):
        for y in (top, low):
            c.segment((x + 0.25, y), (x + 4.75, y), color="muted", width=0.6, dash="dashed")
    c.label((2.5, 3.0), r"-0.17\,^{\circ}", pos="center", color=SLOPE)
    c.text((2.5, 2.3), "for each minute", pos="center", color=SLOPE)
    c.label((7.5, 3.0), r"1.53\,\%", pos="center", color=SLOPE)
    c.text((7.5, 2.3), "for each degree", pos="center", color=SLOPE)
