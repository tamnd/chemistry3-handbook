"""E4, Chapter 6: which reaction is a thermometer and which one a pressure gauge. Entropies and volumes from data/E4/mineral-energies."""

from _e4_gba import (
    AS,
    DIAMOND,
    FULL,
    GARNET,
    GASP,
    GREY,
    KA,
    KS,
    LEAF,
    MICA,
    SWAP,
    WATER,
    Plot,
    ball,
    bold,
    card,
    figure,
    gauge,
    lines,
    page,
    rows,
    table,
    tint,
    volume,
    way,
    words,
)

ENTROPY = {(r["mineral"], r["T_K"]): float(r["S_J_per_mol_K"]) for r in rows("mineral-energies", "pressure.csv")}
ENTROPY["graphite", "900"] = 22.21                           # page 76 of the same report


def entropy(reaction):
    """J/K at 900 K."""
    return sum(n * ENTROPY[m, "900"] for m, n in reaction.items())


def minus(v, digits):
    return f"{v:.{digits}f}".replace("-", "$-$")


@figure("e4-06-steep-or-flat", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Temperature against pressure with two lines that cross at 650 °C. The steep line stands almost upright: it tells the temperature. The flat line rises slowly: it tells the pressure.")
def steep_or_flat(c):
    """E4, Chapter 6, fig:gba-steep-or-flat."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.5, 1.25, 9.0, 6.6), (550, 750), (0, 1.5))
    t0, p0 = 650, gauge(650, 0.1, 0.3)
    p.axes((550, 600, 650, 700, 750), (0, 0.5, 1.0, 1.5), "temperature, °C", "pressure, GPa")
    p.line((t0 - p0 / SWAP, 0), (t0 + (1.5 - p0) / SWAP, 1.5), color=MICA, width=2.0)
    ts = range(550, 751, 10)
    p.points(ts, [gauge(t, 0.1, 0.3) for t in ts], color=GARNET, width=2.0)
    p.ring(t0, p0)
    bold(c, 9.3, 6.3, "steep", pos="right", color=MICA)
    lines(c, 9.3, 5.8, ["garnet and mica", "trade iron for", "magnesium:", "a thermometer"], color=MICA)
    bold(c, 9.3, 3.5, "flat", pos="right", color=GARNET)
    lines(c, 9.3, 3.0, ["garnet, feldspar,", "kyanite, quartz:", "a pressure gauge"], color=GARNET)


@figure("e4-06-iron-magnesium-swap", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Two pairs of boxes, garnet and mica, hot on the left and cooler on the right. When it cools, a magnesium ion goes from garnet to mica and an iron ion goes the other way. The number of seats stays the same.")
def swap(c):
    """E4, Chapter 6, fig:gba-iron-magnesium-swap."""
    page(c, FULL, 2.5)
    for i, (title, garnet_mg, mica_mg) in enumerate((("hot", (1, 4, 6), (0, 2, 3, 6, 7)), ("cooler", (4,), (0, 1, 2, 3, 5, 6, 7)))):
        x = 0.1 + 7.0 * i
        bold(c, x + 3.1, 5.95, title, color=(GARNET, WATER)[i])
        for name, color, y, mg in (("garnet", GARNET, 3.55, garnet_mg), ("mica", MICA, 1.15, mica_mg)):
            card(c, x, y, x + 6.2, y + 1.85, color=color, fill=tint(color, 0.88))
            words(c, x + 0.2, y + 0.92, name, pos="right", color=color)
            for k in range(8):
                u, v = x + 2.15 + 1.05 * (k % 4), y + 1.38 - 0.92 * (k // 4)
                ball(c, u, v, 0.36, LEAF if k in mg else "#57606B", "Mg" if k in mg else "Fe", k=0.6, size="footnotesize")
    way(c, (6.4, 3.45), (7.0, 3.45), color=WATER, width=2.0)
    words(c, 6.73, 0.55, "Seats in each box: 8. Two ions change places in this picture.", color=GREY)


@figure("e4-06-entropy-and-volume", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Five reactions with entropy, volume and slope. Kyanite to andalusite 8.5, 7.37 and 1.1. Kyanite to sillimanite 11.6, 5.71 and 2.0. Andalusite to sillimanite 3.1, minus 1.66 and minus 1.9. Graphite to diamond minus 4.6, minus 1.88 and 2.4. Anorthite to garnet minus 127.0, minus 66.10 and 1.9.")
def entropy_and_volume(c):
    """E4, Chapter 6, fig:gba-entropy-and-volume."""
    page(c, FULL, 2.2)
    body = [["reaction", r"$\Delta S$, J/K", r"$\Delta V$, cm³", "slope, MPa/K"]]
    for name, r in (("kyanite to andalusite", KA), ("kyanite to sillimanite", KS), ("andalusite to sillimanite", AS), ("graphite to diamond", DIAMOND), ("3 anorthite to garnet and more", GASP)):
        s, v = entropy(r), volume(r)
        body.append([name, minus(s, 1), minus(v, 2), minus(s / v, 1)])
    table(c, 0.1, 5.3, (5.9, 2.4, 2.4, 2.5), body, step=0.72)
    words(c, 0.25, 0.5, "At 900 K (627 °C). One MPa for each kelvin is 0.1 GPa for 100 kelvins.", pos="right", color=GREY)


@figure("e4-06-check-thermometer-or-gauge", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Three invented reactions. K: entropy 60, volume 1.5. L: entropy minus 50, volume minus 40. M: entropy 0.5, volume 0.02.")
def check_thermometer_or_gauge(c):
    """E4, Chapter 6, fig:gba-check-thermometer-or-gauge."""
    page(c, FULL, 1.85)
    table(c, 0.6, 4.4, (2.6, 3.0, 3.2, 3.4), [
        ["reaction", r"$\Delta S$, J/K", r"$\Delta V$, cm³", "slope, MPa/K"],
        ["K", "60", "1.5", "?"], ["L", "$-$50", "$-$40", "?"], ["M", "0.5", "0.02", "?"]], step=0.8)
    words(c, 0.75, 0.55, "Three reactions, invented", pos="right", color=GREY)
