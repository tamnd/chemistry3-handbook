"""E4, Chapter 10: the map of iron for waters. The borders come from thermo/nbs270.yaml, the limits of the ground water from Hem 1985, and
the potentials of the Río Tinto from Amils 2014."""

from _e4_rbd import (
    BLACK,
    BROWN,
    FILL,
    FULL,
    GREEN,
    GREY,
    HEM,
    INK,
    IRON,
    LABEL,
    MAG,
    MARK,
    METAL,
    PALE,
    RED,
    WATER,
    Map,
    Plot,
    S,
    blob,
    borders,
    figure,
    ion,
    lines,
    math,
    page,
    ring,
    ten,
    tint,
    words,
)


@figure("e4-10-map-with-stones", size=(FULL, 3.6), aspect="auto", kind="phase-map",
        alt="The map of iron with pH from 0 to 12 and the potential from -0.8 to 1.2 volts, and a stone for each field. Lowest field: iron metal, a meteorite. Middle left: iron with charge 2+, dissolved, with a green ring for clear water and green minerals. Top left corner: iron with charge 3+ in acid water. A narrow wedge from pH 6.75 on: magnetite, a black stone. The large field above it: hematite, a red stone. Dashed lines for water.")
def map_with_stones(c):
    """E4, Chapter 10, fig:rbd-map-with-stones."""
    page(c, FULL, 3.6)
    m = Map(c, (1.3, 1.15, 13.2, 8.45))
    m.water()
    m.sheet()

    def pebble(x, y, color, seed, k=0.2):
        u, v = m.at(x, y)
        c.polygon(blob(u, v, 0.42, seed, flat=0.75), fill=tint(color, k), color=INK, width=1.0, layer=MARK)

    pebble(7.2, 0.42, RED, 3)
    m.text(7.85, 0.47, r"\textbf{hematite}, " + HEM, pos="right")
    m.text(7.85, 0.36, "red stone", pos="right")
    pebble(9.55, -0.50, BLACK, 5)
    m.text(10.05, -0.535, r"\textbf{magnetite}", pos="right")
    c.circle(m.at(1.0, 0.14), 0.36, color=GREEN, fill=tint(WATER, 0.8), width=3.0, layer=MARK)
    m.text(1.6, 0.19, r"\textbf{" + ion(2) + "}: clear water,", pos="right")
    m.text(1.6, 0.08, "green minerals", pos="right")
    m.text(0.12, 1.08, r"\textbf{" + ion(3) + "}", pos="right")
    m.text(0.12, 0.98, "acid", pos="right")
    m.text(0.12, 0.88, "water", pos="right")
    pebble(2.2, -0.69, METAL, 9, 0.5)
    m.text(2.85, -0.69, r"\textbf{iron metal}: a few meteorites", pos="right")


@figure("e4-10-how-much-iron-may-dissolve", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="The iron that water may hold, from a billionth to one mole in a litre in powers of ten, against the potential from -0.5 to 0.3 volts. Three parallel falling lines for pH 5, 6 and 7. The line of pH 5 lies highest. Each begins at the left at a dashed line where water gives hydrogen. On each a ring stands where magnetite takes over; left of it the line climbs more slowly. Two rows are marked: 5 milligrams and 56 micrograms in a litre.")
def how_much(c):
    """E4, Chapter 10, fig:rbd-how-much-iron."""
    page(c, FULL, 3.1)
    p = Plot(c, (1.35, 1.15, 13.2, 7.1), (-0.5, 0.3), (-9, 0))
    for y in range(-9, 1, 3):
        p.line((-0.5, y), (0.3, y), color=PALE, width=0.6)
    p.axes((-0.5, -0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3), (-9, -6, -3, 0), "potential against SHE, V", "dissolved iron, mol/L", fy=ten)
    zero = borders(0)["hem2"]
    f = lambda ph, e: (zero - 3 * S * ph - e) / S                      # noqa: E731
    m0, turn = borders(0)["mag2"], lambda ph: IRON["hemmag"] - S * ph   # magnetite takes over below this potential
    g = lambda ph, e: (m0 - 4 * S * ph - e) / (1.5 * S)                 # noqa: E731
    for ph, color, dash, x in ((5, RED, "solid", 0.062), (6, BROWN, "solid", -0.115), (7, BLACK, "solid", -0.29)):
        left = max(-S * ph, m0 - 4 * S * ph)                            # hydrogen, or the top of the picture
        right = min(0.3, zero - 3 * S * ph + 9 * S)
        mid = max(left, turn(ph))
        assert mid == left or abs(f(ph, mid) - g(ph, mid)) < 1e-6
        p.line((mid, f(ph, mid)), (right, f(ph, right)), color=color, width=2.0, dash=dash)
        if mid > left:
            p.line((left, g(ph, left)), (mid, g(ph, mid)), color=color, width=2.0)
            ring(c, p.at(mid, f(ph, mid)), color)
        if left == -S * ph:
            p.line((left, -9), (left, g(ph, left)), color=color, width=1.0, dash="dashed")
        p.text(x + 0.02, f(ph, x) + 0.1, f"pH {ph}", pos="right", color=color)
    assert round(f(6, -0.1), 1) == -5.2 and round(f(7, -0.23), 1) == -6.0
    for mg, name in ((5, "5 mg in a litre"), (0.0558, "56 µg in a litre")):
        y = math.log10(mg / 55845)
        p.line((0.12 if mg > 1 else 0.155, y), (0.3, y), color=GREY, width=1.0, dash="dotted")
        p.text(0.295, y + 0.45, name, pos="left", color=GREY)


@figure("e4-10-waters-on-the-map", size=(FULL, 3.6), aspect="auto", kind="phase-map",
        alt="The map of iron with five waters. Rain at pH 5.6 and the sea at pH 8.1 are open rings high up in the red field, at 0.89 and 0.74 volts. Ground water is a box from pH 6 to 8 and from -0.10 to 0.20 volts, on the border between dissolved iron and hematite. The Tinto river is a narrow box at pH 2.3 from 0.28 to 0.65 volts. An arrow shows that black mud lies lower. A dashed line for fresh brown mud runs parallel above the border of hematite.")
def waters(c):
    """E4, Chapter 10, fig:rbd-waters-on-the-map."""
    page(c, FULL, 3.6)
    m = Map(c, (1.3, 1.15, 13.2, 8.45))
    m.water(names=False)
    m.sheet()

    def box(x0, y0, x1, y1, color):
        c.polygon([m.at(x0, y0), m.at(x1, y0), m.at(x1, y1), m.at(x0, y1)], fill="white", color=color, width=1.8, layer=FILL)

    box(6, -0.10, 8, 0.20, WATER)
    m.text(8.2, 0.14, "ground water", pos="right")
    box(2.12, 0.28, 2.48, 0.65, BROWN)
    m.text(1.95, 0.5, "Río Tinto", pos="left")
    for x, y, name in ((5.6, 1.229 - S * 5.6 - 0.01, "rain"), (8.1, 0.74, "sea")):
        m.ring(x, y, WATER)
        m.text(x + 0.25, y - 0.075, name, pos="right")
    mud = 0.993                                                         # V at pH 0 for 1 mol/L, from Hem 1985 and NBS 270
    a, b = (mud + 6 * S - 1.2) / 3 / S, 9.6
    m.line((a, 1.2), (b, mud + 6 * S - 3 * S * b), color=BROWN, width=1.6, dash="dashed", layer=LABEL)
    lines(c, *m.at(9.5, -0.12), ["border of", "brown mud"], color=BROWN)
    c.arrow(m.at(6.4, -0.13), m.at(6.4, -0.37), color=INK, width=1.8)
    m.text(6.4, -0.47, "black mud")
    m.text(1.0, 0.2, ion(2))
    m.text(11.0, 0.3, HEM)
    m.text(10.9, -0.53, MAG)
    m.text(3, -0.70, "iron metal", color=GREY)
    m.text(0.55, 1.07, ion(3))


def three(c, height, points, note="", **kw):
    """The bare map with three rings and their letters."""
    page(c, FULL, height)
    m = Map(c, (1.3, 1.15, 13.2, 2.54 * height - 0.72), **kw)
    m.water(names=False)
    m.sheet()
    for name, x, y, side in points:
        m.ring(x, y, INK, name, side)
    return m


@figure("e4-10-check-clear-or-red", size=(FULL, 3.0), aspect="auto", kind="phase-map",
        alt="The map of iron with three rings: A at pH 5 and 0.0 volts, in the field of dissolved iron. B at pH 7.5 and 0.30 volts, in the field of hematite. C at pH 9.5 and -0.42 volts, close to the borders of magnetite.")
def clear_or_red(c):
    """E4, Chapter 10, fig:rbd-check-clear-or-red."""
    m = three(c, 3.0, (("A", 5.0, 0.0, "left"), ("B", 7.5, 0.30, "right"), ("C", 9.5, -0.42, "left")))
    m.text(2.6, 0.1, ion(2))
    m.text(10.2, 0.25, HEM)
    m.text(10.9, -0.53, MAG)
    m.text(3.5, -0.70, "Fe")
    assert IRON["hemmag"] - S * 9.5 > -0.42 > IRON["magfe"] - S * 9.5


@figure("e4-10-problem-three-waters", size=(FULL, 3.0), aspect="auto", kind="phase-map",
        alt="The map of iron with three invented waters as rings: A at pH 6.5 and -0.25 volts, B at pH 8 and 0.40 volts, C at pH 1 and 0.95 volts.")
def problem_three(c):
    """E4, Chapter 10, fig:rbd-three-waters."""
    m = three(c, 3.0, (("A", 6.5, -0.25, "left"), ("B", 8.0, 0.40, "right"), ("C", 1.0, 0.95, "left")))
    assert IRON["hem2"] - 3 * S * 6.5 > -0.25 and IRON["up"] > 1.0 and IRON["ion"] < 0.95
    m.text(2.6, 0.1, ion(2))
    m.text(10.2, 0.25, HEM)
    m.text(10.9, -0.53, MAG)
    m.text(3.5, -0.70, "Fe")


@figure("e4-10-problem-two-seas", size=(FULL, 3.2), aspect="auto", kind="phase-map",
        alt="The map of iron for 0.0001 moles of dissolved iron in a litre, with two rings. The old sea at pH 7.0 and -0.35 volts lies on the dashed end of the border of hematite, inside the field of magnetite. The sea of today at pH 8.1 and 0.74 volts lies high in the field of hematite.")
def two_seas(c):
    """E4, Chapter 10, fig:rbd-two-seas."""
    b = borders(-4)
    m = three(c, 3.2, (), b=b)
    assert abs(b["hem2"] - 3 * S * 7.0 + 0.35) < 0.005 and b["p2"] > 5
    u, v = m.at(7.0, b["hem2"] - 3 * S * 7.0)
    ring(c, (u, v), INK)
    m.line((b["p2"], b["e2"]), (7.0, b["hem2"] - 3 * S * 7.0), color=RED, width=1.6, dash="dashed")
    m.text(6.75, -0.46, r"\textbf{old sea}", pos="left")
    m.ring(8.1, 0.74, INK)
    m.text(8.2, 0.86, r"\textbf{sea of today}", pos="right")
    m.text(2.6, 0.05, ion(2))
    m.text(10.4, 0.3, HEM)
    m.text(10.9, -0.54, MAG)
    m.text(3.5, -0.71, "Fe")
    words(c, 13.2, 2.54 * 3.2 - 0.38, "borders for 10$^{-4}$ mol/L", pos="left", color=GREY)
