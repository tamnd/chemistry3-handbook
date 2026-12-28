"""T4, Chapter 4, Section 2. The measured ammonia divided by the computed one, for four pressures."""

from _t4_04 import ATM, FAR, FAST, FULL, MEASURED, dot, figure, page, plot, poly, share, words

H = 2.7
INK = {375: FAR, 400: "#0F6868", 450: "#B08900", 500: FAST}


@figure("t4-04-ideal-and-measured", size=(FULL, H), kind="graph",
        alt="A graph of measured ammonia divided by computed ammonia against the pressure from 10 to 100 atmospheres, for four temperatures. All points lie above 1. At 375 degrees they go from 1.01 to 1.06, at 400 degrees from 1.05 to 1.07, at 450 degrees from 1.05 to 1.12, and at 500 degrees from 1.12 to 1.15.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 10.9, 5.8), (0, 110), (1.0, 1.2), (10, 30, 50, 100), (1.0, 1.05, 1.1, 1.15, 1.2), "pressure, atm", "measured divided by computed", grid=True, ytick=lambda v: f"{v:.2f}")
    for t, ink in INK.items():
        pts = [(p, MEASURED[t, p] / share(t, p * ATM)) for p in (10, 30, 50, 100)]
        poly(c, at, pts, ink, width=1.0, dash="dashed")
        for p in pts:
            dot(c, *at(*p), colour=ink)
        words(c, 11.1, at(0, pts[-1][1])[1] + {400: 0.16, 375: -0.2}.get(t, 0), f"{t} °C", pos="right", colour=ink)
    words(c, 13.3, 6.35, "points: 1923; divisor: model", pos="left", colour="mutedtext")
