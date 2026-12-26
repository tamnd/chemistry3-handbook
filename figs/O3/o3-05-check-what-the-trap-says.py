"""O3, Chapter 5, fig:hid-check-trap. Rate and products without and with a trap, in three experiments."""

from _o3 import OUT, STRUT, tint
from _o3_05 import INKS, np, page

from chb.figlib import FULL, figure


@figure("o3-05-check-what-the-trap-says", size=(FULL, 2.2), kind="graph",
        alt="Three pairs of bars for three experiments, without and with a trap. Experiment 1: equal heights, and with the trap half of the bar is a new product. Experiment 2: the bar with the trap is much higher, and the extra part is a new product. Experiment 3: two equal bars of the old product.")
def views(c):
    page(c, FULL, 2.2)
    sets = (((1.0, 0.0), (0.5, 0.5)), ((1.0, 0.0), (1.0, 0.9)), ((1.0, 0.0), (1.0, 0.0)))
    high = 1.55
    c.arrow((1.0, 1.25), (1.0, 4.75), color="ink", width=0.9)
    c.text((0.9, 5.1), STRUT + "speed at which the start is used up", pos="right", gap=0)
    for k, both_runs in enumerate(sets):
        x0 = 1.5 + 4.0 * k
        c.segment((x0 - 0.5, 1.25), (x0 + 3.4, 1.25), color="ink", width=0.9)
        for j, (old, new) in enumerate(both_runs):
            x = x0 + 0.1 + 1.55 * j
            c.rounded_rect(x, 1.25, x + 1.0, 1.25 + high * old, 0.01, color=INKS[1], width=0.9, fill=tint(INKS[1], 0.7))
            if new:
                y = 1.25 + high * old
                c.rounded_rect(x, y, x + 1.0, y + high * new, 0.01, color=OUT, width=0.9, fill=tint(OUT, 0.55))
                for s in np.linspace(0.15, 0.85, 4):
                    c.segment((x + s, y), (x + s, y + high * new), color=OUT, width=0.6)
            c.text((x + 0.5, 0.95), STRUT + ("no trap", "with trap")[j], size="footnotesize")
        c.text((x0 + 1.35, 0.5), STRUT + f"experiment {k + 1}")
    c.rounded_rect(7.6, 4.95, 7.95, 5.25, 0.01, color=INKS[1], width=0.9, fill=tint(INKS[1], 0.7))
    c.text((8.1, 5.1), STRUT + "old product", pos="right", gap=0)
    c.rounded_rect(10.4, 4.95, 10.75, 5.25, 0.01, color=OUT, width=0.9, fill=tint(OUT, 0.55))
    c.segment((10.52, 4.95), (10.52, 5.25), color=OUT, width=0.6)
    c.segment((10.63, 4.95), (10.63, 5.25), color=OUT, width=0.6)
    c.text((10.9, 5.1), STRUT + "new product", pos="right", gap=0)
