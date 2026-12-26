"""O3, Chapter 7, fig:ham-push-spread. The rough split of ten guests into the pull and the spread over the ring."""

from _o3_07 import FULL, META, PARA, SIGMA, figure, formula, num, page, say, tint

TEN = ("NH2", "OH", "OCH3", "CH3", "F", "Cl", "CO2H", "COCH3", "CF3", "NO2")


@figure("o3-07-push-and-spread", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two bars for each of ten guests, sigma meta and then sigma para minus sigma meta. NH2 minus 0.16 and minus 0.50. OH 0.12 and "
            "minus 0.49. OCH3 0.12 and minus 0.39. CH3 minus 0.07 and minus 0.10. F 0.34 and minus 0.28. Cl 0.37 and minus 0.14. CO2H 0.36 "
            "and 0.05. COCH3 0.38 and 0.12. CF3 0.43 and 0.11. NO2 0.71 and 0.07.")
def push_and_spread(c):
    page(c, FULL, 3.1)
    y0, scale = 3.55, 3.6
    for v in (-0.4, 0, 0.4, 0.8):
        c.segment((1.1, y0 + scale * v), (13.2, y0 + scale * v), color="ink" if v == 0 else "muted", width=1.0 if v == 0 else 0.4)
        say(c, 0.95, y0 + scale * v, num(v), "mutedtext", "left")
    for k, g in enumerate(TEN):
        x = 1.75 + 1.2 * k
        m, p = SIGMA[g]
        for d, v, colour, mix in ((-0.21, m, META, 0.15), (0.21, p - m, PARA, 0.6)):
            c.polygon([(x + d - 0.19, y0), (x + d + 0.19, y0), (x + d + 0.19, y0 + scale * v), (x + d - 0.19, y0 + scale * v)],
                      fill=tint(colour, mix), color=colour, width=0.7)
        say(c, x, 0.95, formula(g))
    c.polygon([(1.4, 7.05), (1.75, 7.05), (1.75, 7.35), (1.4, 7.35)], fill=tint(META, 0.15), color=META, width=0.7)
    say(c, 1.9, 7.2, r"$\sigma_m$, the pull", META, "right")
    c.polygon([(5.4, 7.05), (5.75, 7.05), (5.75, 7.35), (5.4, 7.35)], fill=tint(PARA, 0.6), color=PARA, width=0.7)
    say(c, 5.9, 7.2, r"$\sigma_p - \sigma_m$, the spread over the ring", PARA, "right")
