"""P6, Chapter 5, fig:stp-opening. The heat capacities of six samples on three stairs."""

from _p6_05 import ENERGY, FULL, GREY, MANY, MARK, R, SMALL, WAY, page, rect, words

from chb.figlib import figure

SAMPLES = ((2.1, "argon", "25 °C", 12.47), (4.2, "hydrogen", "−219 °C", 12.54), (6.3, "nitrogen", "25 °C", 20.81),
           (8.1, "oxygen", "25 °C", 21.06), (10.2, "chlorine", "25 °C", 25.63), (12.2, "iodine", "25 °C", 28.57))


@figure("p6-05-opening-staircase", size=(FULL, 3.5), kind="graph",
        alt="Three stairs with the heights 1.5, 2.5 and 3.5 R. On the first stair argon with 12.5 and hydrogen at minus 219 "
            "degrees Celsius with 12.5 joules per kelvin and mole; on the second nitrogen 20.8 and oxygen 21.1; at the third "
            "chlorine 25.6, which hangs below the stair, and iodine 28.6. Beside the stairs stand the words flying, turning, "
            "shaking.")
def f(c):
    page(c, FULL, 3.5)
    y0, k = 1.25, 1.62
    edge = (1.2, 5.3, 9.2, 13.1)
    say = ((2.3, 0.32), (6.5, 0.32), (10.4, 1.3))            # beside the dashed lines, under the edge of the stair
    for i, (name, color) in enumerate((("flying", WAY), ("turning", MANY), ("shaking", ENERGY))):
        low, top = y0 + (k * (0.5 + i) if i else 0), y0 + k * (1.5 + i)
        rect(c, edge[i], y0, edge[3], top, color=None, fill=color, k=0.86, width=0.0)
        c.segment((edge[i], top), (edge[i + 1], top), width=1.6)
        c.segment((edge[i], low), (edge[i], top), width=1.6)
        words(c, say[i][0], top - say[i][1], name, pos="right", color=color)
        words(c, say[i][0], top - say[i][1] - 0.42, r"$\frac32R$" if not i else "$R$ more", pos="right", color=color, size=SMALL)
    c.segment((edge[0], y0), (edge[3], y0), width=1.0)
    for v in (0, 1, 2, 3):
        c.segment((edge[0] - 0.12, y0 + k * v), (edge[0], y0 + k * v), width=0.8)
        words(c, edge[0] - 0.22, y0 + k * v, str(v), pos="left", size=SMALL)
    words(c, 0.3, 8.45, r"$C_V$ / $R$", pos="right")
    for x, name, t, v in SAMPLES:
        y = y0 + k * v / R
        c.segment((x, y0), (x, y), color=GREY, width=0.5, dash="dashed")
        c.circle((x, y), 0.11, color="ink", width=1.1, fill="white", layer=MARK)
        words(c, x + (0.55 if name == "chlorine" else 0), y + (0 if name == "chlorine" else 0.34), f"{v:.1f}", size=SMALL)
        words(c, x, 0.85, name)
        words(c, x, 0.42, t, size=SMALL, color=GREY)
    words(c, 4.2, 8.45, "numbers at the rings: J/(K mol)", size=SMALL, color=GREY, pos="right")
