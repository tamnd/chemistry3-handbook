"""F2, Chapter 1, fig:rsk-look-for-energy. Six things in a home that hold energy, one for each kind."""

from _f2_01 import CLOTH, HOT, STEEL, WATER, WOOD, candle, flask, gas, table, tint, wavy

from chb.figlib import FULL, figure


@figure("f2-01-look-for-energy", size=(FULL, 3.3), panels=6, cols=3, kind="drawing",
        alt="Six drawings. Height: a heavy pot at the edge of a high shelf. Spring: a stretched rubber band between two fingers of wood. Pressure: a bottle "
            "of sparkling water with its cap on. Heat: a kettle on a flame with steam. Charge: a socket in the wall with a plug. Fuel: a bottle of lamp "
            "oil beside a candle.")
def look_for_energy(*cs):
    for c, cap in zip(cs, ("height", "a stretched spring", "pressure", "heat", "charge", "fuel"), strict=True):
        c.view(-2.2, 2.2, 0, 3.4)
        c.caption = cap
    a, b, d, e, f, g = cs
    a.segment((-2.0, 0.1), (2.0, 0.1), width=0.8)
    a.polygon([(-0.4, 2.0), (2.0, 2.0), (2.0, 2.15), (-0.4, 2.15)], fill=tint(WOOD, 0.45), width=0.8)
    a.path([(1.4, 2.0), (1.9, 1.5)], width=1.6, color=WOOD)
    a.rounded_rect(-0.95, 2.17, 0.35, 2.95, 0.08, fill=tint(STEEL, 0.45), width=1.0)
    a.rounded_rect(-1.05, 2.95, 0.45, 3.08, 0.04, fill=STEEL, color=None)
    a.arrow((-1.35, 2.3), (-1.35, 0.35), color=HOT, width=1.5)
    for s in (-1, 1):
        b.rounded_rect(s * 1.45 - 0.14, 0.1, s * 1.45 + 0.14, 2.6, 0.08, fill=tint(WOOD, 0.5), color=WOOD, width=0.9)
        b.arrow((s * 0.95, 2.45), (s * 0.35, 2.45), color=HOT, width=1.4)
    b.segment((-2.0, 0.1), (2.0, 0.1), width=0.8)
    b.path([(-1.62, 1.75), (1.62, 1.75), (1.62, 1.95), (-1.62, 1.95)], closed=True, color=CLOTH[0], width=1.7)
    d.segment((-2.0, 0.1), (2.0, 0.1), width=0.8)
    flask(d, 0, 0.1, 1.15, 2.75, colour=WATER, fill=0.6, neck=0.36)
    for x, y in ((-0.3, 0.5), (0.1, 0.9), (0.33, 0.45), (-0.15, 1.3), (0.25, 1.5), (-0.35, 1.0)):
        d.circle((x, y), 0.05, fill="white", color=WATER, width=0.5)
    for x, y, u, v in ((-0.62, 1.2, -1, 0), (0.62, 1.2, 1, 0), (-0.62, 0.6, -1, 0), (0.62, 0.6, 1, 0)):
        d.arrow((x + 0.08 * u, y), (x + 0.62 * u, y + v), color=HOT, width=1.3)
    gas(e, 0, 0.1, 1.5, n=7)
    e.path([(-0.95, 0.52), (0.95, 0.52), (0.72, 1.75), (-0.72, 1.75)], closed=True, fill=tint(STEEL, 0.55), width=1.0)
    e.path([(-0.86, 1.05), (-1.45, 1.7), (-1.3, 1.78), (-0.77, 1.45)], closed=True, fill=tint(STEEL, 0.45), width=0.9)
    e.path([(0.55, 1.75), (0.62, 2.35), (-0.62, 2.35), (-0.55, 1.75)], width=2.4, color="ink")
    for x in (-1.75, -1.4):
        wavy(e, (x, 1.95), (x - 0.12, 2.95), HOT, 1.2, waves=2)
    f.rounded_rect(-1.8, 0.75, 0.1, 2.65, 0.15, fill="white", width=1.0)
    f.circle((-0.85, 1.7), 0.7, fill=tint(STEEL, 0.8), width=0.8)
    for s in (-1, 1):
        f.circle((-0.85 + 0.26 * s, 1.7), 0.09, fill="ink", color=None)
    f.path([(2.1, 0.35), (1.6, 0.45), (1.45, 1.2), (1.3, 1.7)], smooth=True, width=2.6)
    f.rounded_rect(0.75, 1.35, 1.35, 2.05, 0.1, fill="ink", color=None)
    for s in (-1, 1):
        f.segment((0.75, 1.7 + 0.18 * s), (0.42, 1.7 + 0.18 * s), width=2.2, color=STEEL)
    table(g, -2.0, 2.0, 0.26, legs=False)
    flask(g, -0.75, 0.26, 1.7, 2.1, colour="#C08A1E", fill=0.6, neck=0.3, label="lamp oil")
    candle(g, 1.15, 0.26, 1.2, 0.34, 0.8)
