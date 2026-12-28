"""E4, Chapter 6: the last problems and the summary. Tables from data/E4/mineral-energies."""

from _e4_gba import (
    CARBON,
    FULL,
    GARNET,
    GREY,
    INK,
    KY,
    MICA,
    PALE,
    SWAP,
    Fields,
    Plot,
    bold,
    card,
    figure,
    garnet,
    gauge,
    lines,
    math,
    page,
    ring,
    tint,
    way,
    words,
)

VALLEY = (("A", 550, 0.05), ("B", 575, 0.06), ("C", 600, 0.08), ("D", 625, 0.10), ("E", 650, 0.12))


@figure("e4-06-problem-a-valley-of-samples", size=(FULL, 2.5), aspect="auto", kind="map",
        alt="A map of a valley 40 km long, seen from above, with five sample places A to E from west to east, 10 km apart. Under each stands a temperature and the share of calcium in the garnet. A 550 °C and 0.05. B 575 and 0.06. C 600 and 0.08. D 625 and 0.10. E 650 and 0.12.")
def valley(c):
    """E4, Chapter 6, fig:gba-problem-a-valley-of-samples."""
    page(c, FULL, 2.5)
    card(c, 0.1, 2.35, 13.3, 6.2, color=GREY, fill="#EEF2EC")
    c.path([(0.3 + 0.13 * k, 3.75 + 0.3 * math.sin(0.13 * k)) for k in range(100)], color="#7DA7CF", width=4.0)
    for i, (name, t, x) in enumerate(VALLEY):
        u = 1.5 + 2.6 * i
        ring(c, (u, 4.3 + (0.45, -0.35, 0.3, 0.2, 0.4)[i]), GARNET)
        bold(c, u, 4.3 + (0.45, -0.35, 0.3, 0.2, 0.4)[i] + 0.45, name)
        words(c, u, 1.75, f"{t} °C")
        words(c, u, 1.2, f"{x:.2f}", color=GARNET)
    c.segment((1.5, 2.85), (4.1, 2.85), color=INK, width=1.6)
    words(c, 4.3, 2.85, "10 km", pos="right")
    way(c, (11.9, 5.75), (12.9, 5.75))
    words(c, 11.75, 5.75, "east", pos="left")
    words(c, 0.2, 0.5, "red: share of calcium in the garnet. Invented.", pos="right", color=GREY)


@figure("e4-06-problem-two-lines", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A grid of temperature from 600 to 750 °C and pressure from 0 to 1.2 GPa with two lines. The steep one goes through 0.2 GPa at 650 °C and rises 0.0233 GPa for each kelvin. The flat one goes from 0.82 GPa at 600 °C to 1.05 GPa at 750 °C.")
def two_lines(c):
    """E4, Chapter 6, fig:gba-problem-two-lines."""
    page(c, FULL, 3.0)
    p = Plot(c, (1.5, 1.25, 9.4, 6.8), (600, 750), (0, 1.2))
    for k in range(1, 13):
        p.line((600, 0.1 * k), (750, 0.1 * k), color=PALE, width=0.6)
    for k in range(1, 16):
        p.line((600 + 10 * k, 0), (600 + 10 * k, 1.2), color=PALE, width=0.6)
    p.axes((600, 650, 700, 750), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), "temperature, °C", "pressure, GPa", fy="{:.1f}")
    p.line((650 - 0.207 / SWAP, 0), (650 + (1.2 - 0.207) / SWAP, 1.2), color=MICA, width=2.0)
    p.line((600, gauge(600, 0.1, 0.3)), (750, gauge(750, 0.1, 0.3)), color=GARNET, width=2.0)
    lines(c, 9.75, 6.1, ["garnet and mica:", "the thermometer"], color=MICA)
    lines(c, 9.75, 4.6, ["garnet, feldspar,", "kyanite, quartz:", "the pressure gauge"], color=GARNET)


@figure("e4-06-summary-side-by-side", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Four cards. Which mineral: kyanite, a field on a map. How hot: iron and magnesium between garnet and mica, a steep line, 650 °C. What pressure: calcium between garnet and feldspar, a flat line, 0.90 GPa. How deep: divide by density and gravity, 31 km.")
def summary(c):
    """E4, Chapter 6, fig:gba-summary-side-by-side."""
    page(c, FULL, 2.7)
    cards = (("which mineral?", "a field", "kyanite", KY), ("how hot?", "a steep line", "650 °C", MICA), ("what pressure?", "a flat line", "0.90 GPa", GARNET), ("how deep?", "over $\\rho g$", "31 km", CARBON))
    for i, (ask, how, result, color) in enumerate(cards):
        x = 0.1 + 3.35 * i
        card(c, x, 0.2, x + 3.15, 6.6, color=color, fill=None)
        words(c, x + 1.57, 6.1, ask)
        words(c, x + 1.57, 1.75, how, color=GREY)
        bold(c, x + 1.57, 0.85, result, color=color)
        frame = (x + 0.5, 2.5, x + 2.7, 5.4)
        if i == 0:
            Fields(c, frame)
        elif i < 3:
            q = Plot(c, frame, (0, 1), (0, 1))
            q.axes()
            q.line(*(((0.35, 0), (0.65, 1)) if i == 1 else ((0, 0.42), (1, 0.62))), color=color, width=2.4)
        else:
            c.polygon([(frame[0], 2.5), (frame[2], 2.5), (frame[2], 5.0), (frame[0], 5.0)], color=color, fill=tint(color, 0.8), width=0.9)
            way(c, (x + 1.1, 5.0), (x + 1.1, 2.9), color=GARNET, width=2.2)
            garnet(c, x + 1.9, 3.0, 0.3)
