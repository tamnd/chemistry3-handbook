"""F2, Chapter 4, fig:wei-syringe. A syringe without a needle: the front edge of the plunger gives the volume."""

from _f2_04 import PUSH, STEEL, WATER, tint

from chb.figlib import WIDE, figure


@figure("f2-04-syringe-for-a-millilitre", size=(WIDE, 1.75), kind="apparatus",
        alt="A plastic syringe without a needle, with numbers from 1 to 5 millilitres. The front edge of its black plunger, the edge next to the water, "
            "stands at 3 millilitres.")
def syringe(c):
    c.view(-2.6, 13.6, -3.0, 3.0)
    R, L = 1.05, 1.35
    c.polygon([(-0.0, -R), (3 * L, -R), (3 * L, R), (0, R)], fill=tint(WATER, 0.62), color=None)
    c.polygon([(-1.6, -0.2), (0, -0.25), (0, 0.25), (-1.6, 0.2)], fill=tint(WATER, 0.62), color=None)
    c.polygon([(3 * L, -R), (3 * L + 0.9, -R), (3 * L + 0.9, R), (3 * L, R)], fill="#33383D", color="ink", width=0.6)
    c.polygon([(3 * L + 0.9, -0.3), (12, -0.3), (12, 0.3), (3 * L + 0.9, 0.3)], fill=tint(STEEL, 0.75), width=0.8)
    c.polygon([(12, -1.2), (12.35, -1.2), (12.35, 1.2), (12, 1.2)], fill=tint(STEEL, 0.6), width=0.8)
    c.path([(-1.6, 0.2), (0, 0.25), (0, R), (6.1 * L, R), (6.1 * L, 1.75)], width=1.1)
    c.path([(-1.6, -0.2), (0, -0.25), (0, -R), (6.1 * L, -R), (6.1 * L, -1.75)], width=1.1)
    for i in range(0, 26):
        n = 0.62 if i % 5 == 0 else 0.34
        x = i * L / 5
        c.segment((x, R), (x, R - n), width=0.7, color="white" if 3 * L < x < 3 * L + 0.9 else "ink")
        if i % 5 == 0:
            c.text((x, R), f"{i // 5}", pos="above", gap=3)
    c.text((5.6 * L, R), "mL", pos="above", gap=3)
    c.path([(3 * L, -2.2), (3 * L, -1.15)], color=PUSH, width=1.2, arrow="->")
    c.text((3 * L, -2.25), "front edge: 3.0 mL", pos="below", color=PUSH, gap=1)
