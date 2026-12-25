"""O3, Chapter 2: data lab strain plot."""

from _o3_02 import strain
from _o3_02_draw import FULL, page, axes, CENTRE, IN, OUT, tint, words, figure


@figure("o3-02-data-lab-strain-plot", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Left, the strain of the rings from three to eight, with three marks for three steps of the chain. At each ring "
            "the three marks lie nearly on top of each other: about 115, 109, 27, 1, 27 and 40 kilojoules per mole. Right, "
            "only the ring of six on a scale from 0 to 3: 1.1, 1.3 and 1.7, with a bar for the error of the flame, 0.8 up and "
            "down.")
def data_lab_strain_plot(c):
    page(c, FULL, 2.95)
    STEPS = ((-20.70, CENTRE, "octane and butane"), (-20.733, IN, "octane and ethane"), (-20.80, OUT, "butane and ethane"))
    def mark(p, k, ink):
        x, y = p
        if k == 0:
            c.circle(p, 0.12, fill="white", color=ink, width=1.3)
        elif k == 1:
            c.polygon([(x, y + 0.15), (x + 0.15, y), (x, y - 0.15), (x - 0.15, y)], fill=tint(ink, 0.6), color=ink, width=1.1)
        else:
            c.polygon([(x - 0.14, y - 0.1), (x + 0.14, y - 0.1), (x, y + 0.16)], fill=tint(ink, 0.3), color=ink, width=1.1)
    at = axes(c, (1.3, 7.3, 1.3, 6.6), (2.5, 8.7), (0, 125), [3, 4, 5, 6, 7, 8], [0, 25, 50, 75, 100, 125], "number of $\\mathrm{CH_2}$ groups", "strain, kJ/mol")
    near = axes(c, (9.2, 12.6, 1.3, 4.6), (0, 3), (0, 3), [], [0, 1, 2, 3], "the ring of six alone", "")
    for k, (s, ink, name) in enumerate(STEPS):
        for n in range(3, 9):
            x, y = at(n, strain(n, s))
            mark((x + 0.17 * (k - 1), y), k, ink)
        v = strain(6, s)
        x, y = near(0.7 + 0.8 * k, v)
        c.segment(near(0.7 + 0.8 * k, v - 0.79), near(0.7 + 0.8 * k, v + 0.79), color=ink, width=0.9)
        mark((x, y), k, ink)
        words(c, x + 0.2, y, f"{v:.1f}", ink, pos="right")
        mark((8.75, 6.55 - 0.44 * k), k, ink)
        words(c, 9.05, 6.55 - 0.44 * k, name, ink, pos="right")
