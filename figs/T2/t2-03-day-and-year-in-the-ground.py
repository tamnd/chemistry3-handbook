"""T2, Chapter 3, fig:cdc-day-and-year-in-the-ground. The wave of the day and the wave of the year. On screen the interactive cdc-day-and-year."""

from _t2_03 import BACK, COLD, DAY, FULL, GREY, HEAT, YEAR, figure, goes, graph, ground, math, page, says, tint, words


@figure("t2-03-day-and-year-in-the-ground", size=(FULL, 3.4), kind="graph",
        alt="Two graphs of the depth against the change from the mean temperature, each with four curves. For the day the scale of the depth goes to 50 "
            "centimetres, and for the year to 9 metres. The curves are the same and die out downwards between two dashed lines.")
def views(c):
    page(c, FULL, 3.4)
    for x, period, unit, scale, ticks, names, title in (
            (1.3, DAY, "cm", 100, [0, 12, 24, 36, 48], ("warmest hour", "6 h later", "12 h later", "18 h later"), "a day"),
            (8.0, YEAR, "m", 1, [0, 2.2, 4.4, 6.6, 8.8], ("warmest day", "3 months later", "6 months later", "9 months later"), "a year")):
        d = goes(period) * scale
        put = lambda u, z, x=x: (x + 2.45 + 2.3 * u, 6.4 - 1.17 * z)                        # noqa: E731
        assert abs(ticks[1] - d) < 0.03 * d
        c.segment(put(-1.06, 0), put(1.06, 0), color="ink", width=1.0)
        c.segment(put(0, 0), put(0, 4.1), color=GREY, width=0.7)
        for s in (1, -1):
            c.path([put(s * math.exp(-k / 20), k / 20) for k in range(83)], color=GREY, width=0.8, dash="dashed")
        for k, (ink, w, dash) in enumerate(((HEAT, 2.1, "solid"), (HEAT, 1.4, "dashed"), (COLD, 2.1, "solid"), (COLD, 1.4, "dashed"))):
            c.path([put(ground(j / 20, k / 4), j / 20) for j in range(83)], color=ink, width=w, dash=dash)
        for j, t in enumerate(ticks):
            c.segment(put(-1.06, j), put(-1.0, j), color="ink", width=0.8)
            words(c, put(-1.1, j)[0], put(0, j)[1], f"{t:g}", pos="left")
            if j:
                c.segment(put(-1.0, j), put(1.06, j), color=tint(GREY, 0.75), width=0.4, layer=BACK)
        words(c, x + 2.45, 8.2, title)
        words(c, x - 0.95, 7.0, f"depth in {unit}", pos="right")
        words(c, put(-0.55, 0)[0], 7.45, "colder", colour=COLD)
        words(c, put(0.6, 0)[0], 7.45, "warmer", colour=HEAT)
        for k, (name, ink, w, dash) in enumerate(zip(names, (HEAT, HEAT, COLD, COLD), (2.1, 1.4, 2.1, 1.4), ("solid", "dashed") * 2, strict=True)):
            xx, yy = x - 0.4 + 2.75 * (k // 2), 1.0 - 0.45 * (k % 2)
            c.segment((xx, yy), (xx + 0.45, yy), color=ink, width=w, dash=dash)
            words(c, xx + 0.5, yy, name, pos="right")
    says(c, 13.2, 0.1, "computed")
