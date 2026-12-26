"""P6, Chapter 7, fig:keq-move-floor. The still picture of the moving figure: three settings of the ladder Y."""

from _p6_07 import ENERGY, FULL, GREY, MANY, R, SMALL, WAY, equal_steps, exp, page, rect, words

from chb.figlib import figure

SETTINGS = ((5, 0.5, 200, 15), (5, 0.5, 1000, 78), (5, 8, 1000, 25))                # floor and step of Y in kJ/mol, T, share of Y in %


@figure("p6-07-move-the-floor", size=(FULL, 2.75), kind="energy-profile",
        alt="Three panels with the ladders X and Y; the floor of Y lies 5 kJ/mol higher. With steps of 0.5 kJ/mol at 200 kelvin Y has 15 percent, "
            "and at 1000 kelvin 78 percent. With steps of 8 kJ/mol at 1000 kelvin Y has 25 percent.")
def f(c):
    page(c, FULL, 2.75)
    for i, (e_y, d, t, percent) in enumerate(SETTINGS):
        x0, y0, k, kt = 0.55 + 4.42 * i, 1.35, 0.235, R * t / 1000
        qx, qy = equal_steps(4 / kt)[0], equal_steps(d / kt)[0]
        y_part = qy * exp(-e_y / kt)
        share = y_part / (qx + y_part)
        assert round(100 * share) == percent, share
        for x, color, e0, step in ((x0, WAY, 0, 4), (x0 + 1.95, MANY, e_y, d)):
            for j in range(60):
                e = e0 + step * j
                if e > 17:
                    break
                w = 1.6 * exp(-e / kt)
                c.segment((x, y0 + k * e), (x + 1.7, y0 + k * e), color=GREY, width=0.4)
                if w > 0.01:
                    high = min(0.2, 0.72 * k * step)
                    rect(c, x, y0 + k * e, x + w, y0 + k * e + high, color=color, fill=color, k=0.35, width=0.5)
        c.segment((x0 - 0.17, y0), (x0 - 0.17, y0 + k * e_y), color=ENERGY, width=1.4, arrow="->")
        words(c, x0 + 0.85, 0.95, "X", color=WAY)
        words(c, x0 + 2.8, 0.95, "Y", color=MANY)
        words(c, x0 + 1.85, 6.4, f"{t} K", color=ENERGY)
        words(c, x0 + 1.85, 5.9, f"steps of Y: {d} kJ/mol", size=SMALL)
        words(c, x0 + 1.85, 0.35, f"share of Y: {percent} \\%", color=MANY)
    for x in (4.65, 9.07):
        c.segment((x, 0.2), (x, 6.6), color=GREY, width=0.5)
