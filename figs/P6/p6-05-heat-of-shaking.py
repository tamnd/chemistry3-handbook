"""P6, Chapter 5, fig:stp-shaking-heat. The heat capacity of a ladder with equal steps, with nine bonds at 25 degrees Celsius."""

from _p6_05 import ENERGY, FULL, GREY, MARK, ROOM, SMALL, TEX, THETA_V, exp, log, page, shaking, words

from chb.figlib import figure

HANG = {"H2": 1.85, "HD": 2.42, "D2": 2.95, "N2": 3.45, "HI": 3.93, "CO": 4.45, "O2": 5.0}          # the place of a name, cm


@figure("p6-05-heat-of-shaking", size=(FULL, 3.1), kind="graph",
        alt="A curve that rises from 0 to one R, against the temperature divided by that of the bond, on a scale of powers. It has "
            "0.005 at one tenth, one half at one third and 0.92 at one. Six bonds from hydrogen to CO sit at the foot, oxygen at "
            "0.03, chlorine at 0.57 and iodine at 0.92.")
def f(c):
    page(c, FULL, 3.1)
    x0, y0, k, h = 1.5, 1.35, 5.6, 5.0

    def at(x, v):
        return x0 + k * (log(x / 0.04) / log(10)), y0 + h * v

    c.segment((x0, y0), (13.0, y0), width=0.9)
    c.segment((x0, y0), (x0, y0 + 1.12 * h), width=0.9)
    for x, s in ((0.05, "0.05"), (0.1, "0.1"), (0.2, "0.2"), (0.3333, r"$\frac13$"), (0.5, "0.5"), (1, "1"), (2, "2"), (4, "4")):
        c.segment(at(x, 0), (at(x, 0)[0], y0 - 0.1), width=0.8)
        words(c, at(x, 0)[0], y0 - 0.37, s, size=SMALL)
    for v in (0, 0.5, 1):
        c.segment((x0 - 0.1, y0 + h * v), (x0, y0 + h * v), width=0.8)
        words(c, x0 - 0.18, y0 + h * v, str(v), pos="left", size=SMALL)
    words(c, 7.2, 0.38, r"$T/\theta_\mathrm{v}$")
    words(c, 0.3, y0 + 1.12 * h + 0.35, r"$C_\mathrm{vib}\,/\,R$", pos="right")
    c.segment((x0, y0 + h), (13.0, y0 + h), color=GREY, width=0.8, dash="dashed")
    pts = [0.04 * exp(i / 60 * log(4.4 / 0.04)) for i in range(61)]
    c.path([at(x, shaking(1, x)) for x in pts], color=ENERGY, width=1.7)
    for g, th in THETA_V.items():
        x = ROOM / th
        p = at(x, shaking(th, ROOM))
        c.circle(p, 0.1, color=ENERGY, fill="white", width=1.2, layer=MARK)
        if g in HANG:
            q = (HANG[g], y0 + 1.25)
            c.segment((p[0], p[1] + 0.12), (q[0], q[1] - 0.2), color=GREY, width=0.5)
            words(c, *q, TEX[g], size=SMALL)
        elif g == "I2":
            words(c, p[0] + 0.15, p[1] - 0.3, TEX[g], pos="right", size=SMALL)
        else:
            words(c, p[0] - 0.18, p[1] + 0.25, TEX[g], pos="left", size=SMALL)
