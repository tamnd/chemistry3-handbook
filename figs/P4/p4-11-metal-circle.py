"""P4, Chapter 11, fig:hel-metal-circle. The circle of the invented ion M: X gives it an electron, and it gives one to Y."""

from _p4_11 import FORMED, FORWARD, HIDDEN, USED, WIDE, math, page, pill, ring, way

from chb.figlib import figure

MID, R = (5.4, 3.35), 2.15


def around(a, r=R):
    return MID[0] + r * math.cos(math.radians(a)), MID[1] + r * math.sin(math.radians(a))


@figure("p4-11-metal-circle", size=(WIDE, 2.6), kind="mechanism",
        alt="A ring with two arrows. M with three charges stands on the left and M with two charges on the right. Over the upper arrow X comes in and "
            "X plus goes out. Under the lower arrow Y comes in and Y minus goes out.")
def circle(c):
    page(c, WIDE, 2.6)
    ring(c, MID, R, 160, 20)
    ring(c, MID, R, -20, -160)
    pill(c, *around(180), "\\mathrm{M^{3+}}", FORWARD, 0.75, 0.42, math=True)
    pill(c, *around(0), "\\mathrm{M^{2+}}", FORWARD, 0.75, 0.42, math=True)
    for s in (1, -1):
        y = MID[1] + s * (R + 0.07)
        turn = [(MID[0] - s * 1.75 + s * 3.5 * u, y + s * 0.85 * (2 * u - 1) ** 2) for u in [i / 30 for i in range(31)]]
        way(c, *turn, color=HIDDEN, width=1.3)
    c.label((MID[0] - 1.8, MID[1] + R + 0.95), "\\mathrm{X}", pos="left", gap=4, color=USED)
    c.label((MID[0] + 1.8, MID[1] + R + 0.95), "\\mathrm{X^+}", pos="right", gap=4, color=FORMED)
    c.label((MID[0] + 1.8, MID[1] - R - 0.95), "\\mathrm{Y}", pos="right", gap=4, color=USED)
    c.label((MID[0] - 1.8, MID[1] - R - 0.95), "\\mathrm{Y^-}", pos="left", gap=4, color=FORMED)
    c.label((MID[0], MID[1] + R - 0.3), "k_\\mathrm{a}", pos="below", gap=1)
    c.label((MID[0], MID[1] - R + 0.3), "k_\\mathrm{b}", pos="above", gap=1)
    c.text((MID[0], MID[1] + 0.25), "an electron on,", pos="center", color="muted")
    c.text((MID[0], MID[1] - 0.25), "an electron off", pos="center", color="muted")
