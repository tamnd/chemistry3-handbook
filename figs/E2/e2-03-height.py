"""E2, Chapter 3: the air with height. Slices, the law, molecules by height, two temperatures, the stairs and the balloons."""

from _e2_03 import (
    AIR,
    BACK,
    COMPUTED,
    FINE,
    FULL,
    GREY,
    INK,
    STUFF,
    Plot,
    figure,
    ground,
    law,
    math,
    np,
    page,
    scale_height,
    sounding,
    standard,
    tint,
    words,
)

NORTH = "#7C3AED"          # the balloon of Alaska


@figure("e2-03-thin-layers", size=(FULL, 3.4), kind="graph",
        alt="A column of air cut into eight slices of one kilometre, dark at the ground and pale above. On the borders stand the pressures 1000, 867, 751, 651, 564, 489, 424, 367 and 318 hPa. Beside each slice a bar shows its own weight as a pressure, from 133 hPa for the lowest one to 49 for the highest.")
def slices(c):
    page(c, FULL, 3.4)
    base, high = 0.85, 0.82
    share = 1 / 7.5
    p = [1000 * (1 - share) ** k for k in range(9)]
    ground(c, 3.2, 5.6, base)
    for k in range(8):
        y = base + high * k
        c.polygon([(3.2, y), (5.6, y), (5.6, y + high), (3.2, y + high)], fill=tint(AIR, 1 - 0.8 * p[k] / 1000), color="white", width=0.8, layer=BACK)
        own = p[k] - p[k + 1]
        c.polygon([(8.6, y + 0.2), (8.6 + own * 0.026, y + 0.2), (8.6 + own * 0.026, y + high - 0.2), (8.6, y + high - 0.2)], fill=tint(AIR, 0.35), color=AIR, width=0.8)
        words(c, 8.75 + own * 0.026, y + high / 2, f"{own:.0f}", pos="right", size=FINE)
        c.path([(5.7, y + 0.06), (5.85, y + high / 2), (5.7, y + high - 0.06)], color=GREY, width=0.6)
    for k in range(9):
        y = base + high * k
        c.segment((3.1, y), (3.2, y), color=INK, width=0.7)
        words(c, 2.95, y, str(k), pos="left", size=FINE)
        words(c, 6.15, y, f"{p[k]:.0f}", COMPUTED, pos="right")
    words(c, 2.95, 7.95, "height, km", pos="center")
    words(c, 6.5, 7.95, "pressure, hPa", COMPUTED)
    words(c, 10.4, 7.95, "what the slice takes away, hPa", AIR)
    c.arrow((4.4, 7.45), (4.4, 7.9), color=GREY, width=1.0)
    words(c, 7.2, 0.3, "Each slice is 13.3 percent lighter than the one below it.", GREY, size=FINE)


@figure("e2-03-pressure-with-height", size=(FULL, 3.5), kind="graph",
        alt="Height from 0 to 16 kilometres against pressure from 0 to 1000 hPa. A falling line, computed with a scale height of 7.5 kilometres, goes from 1013 hPa at the ground to 507 at 5.2 kilometres and 120 at 16. Small crosses of the standard atmosphere lie close to it. Marks for the highest mountain at 8.8 kilometres and an aeroplane at 10 kilometres.")
def pressure(c):
    page(c, FULL, 3.5)
    p = Plot(c, (1.6, 1.3, 12.6, 8.0), (0, 1050), (0, 16))
    p.axes(range(0, 1001, 200), range(0, 17, 2), "pressure, hPa", "height, km")
    for y in range(2, 17, 2):
        p.level(y, color=tint(GREY, 0.75), width=0.4, dash="solid")
    z = np.linspace(0, 16, 200)
    p.points(law(z), z, COMPUTED, 2.0)
    for k in range(17):
        plus(c, *p.at(standard(float(k))[1], k))
    half = 7.5 * math.log(2)
    c.path([p.at(506.6, 0), p.at(506.6, half), p.at(0, half)], color=STUFF, width=1.0, dash="dashed")
    p.text(20, 4.6, "one half of 1013 hPa, at 5.2 km", STUFF, pos="right", size=FINE, halo=True)
    p.level(8.849, 330, 890, INK, 0.9)
    c.polygon([p.at(810, 7.2), p.at(890, 8.849), p.at(940, 8.0), p.at(970, 8.3), p.at(1040, 7.2)], fill="#D1D5DB", color=INK, width=0.8)
    p.text(425, 8.4, "the highest mountain, 8.8 km", pos="right", size=FINE)
    p.level(10, 280, 830, INK, 0.9)
    plane(c, *p.at(920, 10.1))
    p.text(425, 10.4, "an aeroplane, 10 km", pos="right", size=FINE)
    c.segment(p.at(560, 14.6), p.at(620, 14.6), color=COMPUTED, width=2.0)
    p.text(640, 14.6, "the law, $H = 7.5$ km", COMPUTED, pos="right", size=FINE)
    plus(c, *p.at(590, 13.6))
    p.text(640, 13.6, "the standard atmosphere", pos="right", size=FINE)


def plus(c, x, y, r=0.13):
    """The mark of a number out of a table that is computed and not measured."""
    c.segment((x - r, y), (x + r, y), color=INK, width=1.1)
    c.segment((x, y - r), (x, y + r), color=INK, width=1.1)


def plane(c, x, y, s=0.75):
    """An aeroplane that flies to the right."""
    c.polygon([(x - s, y + 0.05), (x - 0.95 * s, y + 0.42 * s), (x - 0.8 * s, y + 0.42 * s), (x - 0.62 * s, y + 0.14), (x + 0.7 * s, y + 0.14), (x + s, y + 0.02),
               (x + 0.75 * s, y - 0.09), (x - 0.8 * s, y - 0.09)], fill="white", color=INK, width=0.9)
    c.polygon([(x - 0.05 * s, y), (x + 0.25 * s, y), (x - 0.25 * s, y - 0.42 * s), (x - 0.42 * s, y - 0.42 * s)], fill="#D1D5DB", color=INK, width=0.8)


@figure("e2-03-half-and-half", size=(FULL, 3.4), kind="particles",
        alt="One hundred dots in a frame that is 40 kilometres high. Fifty dots crowd below a line at 5.2 kilometres. The other fifty are spread above it, thinner and thinner, and the last one is near 35 kilometres.")
def half(c):
    page(c, FULL, 3.4)
    p = Plot(c, (1.6, 0.75, 9.0, 7.9), (0, 1), (0, 40))
    rng = np.random.default_rng(8)
    z = -7.5 * np.log(1 - (np.arange(100) + rng.uniform(0.05, 0.95, 100)) / 100)
    line = 7.5 * math.log(2)
    low = z < line
    assert low.sum() == 50 and z.max() < 40
    xs = []
    for k in range(100):                   # apart from the ones below it
        best = max(rng.uniform(0.03, 0.97, 60), key=lambda u: min([math.hypot(7.4 * (u - v), 0.179 * (z[k] - w)) for v, w in xs[-30:]] or [1]))
        xs.append((best, z[k]))
    p.level(line, color=STUFF, width=1.2)
    p.dots([u for u, _ in xs[:50]], z[:50], 2.4, AIR)
    p.dots([u for u, _ in xs[50:]], z[50:], 2.4, STUFF)
    p.axes((), range(0, 41, 10), "", "height, km")
    c.segment((9.0, 0.75), (9.0, 7.9), color=INK, width=0.8)
    for a, b, said, ink in ((0, line, "50 below 5.2 km", AIR), (line, 40, "50 above 5.2 km", STUFF)):
        y0, y1 = p.at(0, a)[1] + 0.05, p.at(0, b)[1] - 0.05
        c.path([(9.2, y0), (9.35, y0), (9.35, y1), (9.2, y1)], color=ink, width=0.9)
        words(c, 9.55, (y0 + y1) / 2, rf"\textbf{{{said}}}", ink, pos="right")
    words(c, 9.55, 3.8, "most of these are still", GREY, pos="right", size=FINE)
    words(c, 9.55, 3.4, "below 20 km", GREY, pos="right", size=FINE)


@figure("e2-03-climb", size=(FULL, 3.3), kind="graph",
        alt="Two columns with 60 molecules each. Left cold air of 220 K, crowded near the ground. Right warm air of 300 K, spread higher. A dashed line at 5 kilometres: above it are 28 molecules in the cold column, 466 hPa, and 34 in the warm one, 573 hPa.")
def climb(c):
    page(c, FULL, 3.3)
    for x0, kelvin, ink, pale, said in ((1.7, 220, "#1D4ED8", "#DBEAFE", "cold air, 220 K"), (8.0, 300, "#B45309", "#FEF3C7", "warm air, 300 K")):
        s = scale_height(kelvin)
        p = Plot(c, (x0, 0.8, x0 + 2.9, 7.4), (0, 1), (0, 24))
        c.polygon([(x0, 0.8), (x0 + 2.9, 0.8), (x0 + 2.9, 7.4), (x0, 7.4)], fill=pale, color=None, layer=BACK)
        z = [-s * math.log(1 - (k + 0.5) / 60) for k in range(60)]
        spots = [((0.09 + 0.618034 * k) % 1 * 0.9 + 0.05, v) for k, v in enumerate(z)]
        inside = [q for q in spots if q[1] < 23.6]
        p.dots([u for u, _ in inside], [v for _, v in inside], 2.3, ink)
        p.axes((), range(0, 25, 5) if x0 < 5 else (), "", "")
        c.segment((x0 + 2.9, 0.8), (x0 + 2.9, 7.4), color=INK, width=0.8)
        words(c, x0 + 1.45, 7.8, rf"\textbf{{{said}}}", ink)
        up = sum(1 for v in z if v > 5)
        y = p.at(0, 5)[1]
        c.segment((x0, y), (x0 + 3.1, y), color=STUFF, width=1.3, dash="dashed")
        words(c, x0 + 3.2, y, rf"\textbf{{{float(law(5, s)):.0f} hPa}}", STUFF, pos="right")
        words(c, x0 + 3.2, y + 0.55, f"{up} are above", STUFF, pos="right", size=FINE)
        words(c, x0 + 3.2, 0.95, "1013 hPa", pos="right", size=FINE)
        words(c, x0 + 1.45, 0.35, f"$H = {s:.1f}$ km", GREY, size=FINE)
    words(c, 0.2, 7.8, "km", pos="right", size=FINE)


@figure("e2-03-check-mountain", size=(FULL, 3.6), kind="graph",
        alt="Squared paper. Height from 0 to 14 kilometres against pressure from 0 to 1000 hPa, with a line for each kilometre and each 50 hPa. A falling curve goes from 1000 hPa at the ground through 513 at 5 kilometres and 264 at 10 kilometres.")
def paper(c):
    page(c, FULL, 3.6)
    p = Plot(c, (1.5, 1.3, 12.9, 8.3), (0, 1000), (0, 14))
    for v in range(0, 1001, 50):
        p.upright(v, color=tint(GREY, 0.45 if v % 200 == 0 else 0.7), width=0.6 if v % 200 == 0 else 0.4, dash="solid")
    for y in range(15):
        p.level(y, color=tint(GREY, 0.45 if y % 2 == 0 else 0.7), width=0.6 if y % 2 == 0 else 0.4, dash="solid")
    p.axes(range(0, 1001, 200), range(0, 15, 2), "pressure, hPa", "height, km")
    z = np.linspace(0, 14, 200)
    p.points(law(z, p0=1000), z, COMPUTED, 2.0)


@figure("e2-03-temperature-with-height", size=(FULL, 3.6), kind="graph",
        alt="Height from 0 to 30 kilometres against temperature from minus 80 to 30 degrees Celsius. The balloon of Hilo: 27 degrees at the ground, a nearly straight fall to minus 78 degrees at 16 kilometres, then warmer again, minus 41 degrees at 30 kilometres. The balloon of Alaska: minus 2 degrees above the ground, a fall to minus 51 near 9 kilometres, then nearly even. A grey line for the standard atmosphere lies between them.")
def temperature(c):
    page(c, FULL, 3.6)
    p = Plot(c, (1.5, 1.3, 12.9, 8.3), (-85, 35), (0, 31))
    for v in range(-80, 31, 20):
        p.upright(v, color=tint(GREY, 0.75), width=0.4, dash="solid")
    for y in range(5, 31, 5):
        p.level(y, color=tint(GREY, 0.75), width=0.4, dash="solid")
    p.axes(range(-80, 31, 20), range(0, 31, 5), "temperature, °C", "height, km")
    z = np.linspace(0, 31, 300)
    p.points([standard(float(v))[0] - 273.15 for v in z], z, GREY, 1.6)
    south = [(z, t) for z, t, _, _ in sounding("hilo") if t is not None and z <= 31]
    north = sorted((z, t) for z, t, _, _ in sounding("utqiagvik") if t is not None and z <= 31)
    # the turn over Alaska: 284 hPa and -51.3 degrees C were sent without a height, so it is computed from the level of 300 hPa below it
    low, turn = next(r for r in sounding("utqiagvik") if r[2] == 300.0), next(r for r in sounding("utqiagvik") if r[3] == "tropopause")
    tip = low[0] + 8.314 * (273.15 + (low[1] + turn[1]) / 2) / (0.02897 * 9.81) * math.log(low[2] / turn[2]) / 1000
    north = sorted([*(r for r in north if r[0] == r[0]), (tip, turn[1])])
    p.dots([t for _, t in south], [z for z, _ in south], 1.3, "#C2410C")
    p.points([t for _, t in north], [z for z, _ in north], NORTH, 0.8)
    p.dots([t for _, t in north], [z for z, _ in north], 2.4, NORTH)
    p.text(8, 6.5, "Hilo, Hawaii", "#C2410C", pos="right")
    p.text(-56, 2.4, "Utqia\\.{g}vik, Alaska", NORTH, pos="center")
    p.text(-58, 9.4, "the standard", GREY, pos="left", size=FINE)
    p.text(-58, 7.7, "atmosphere", GREY, pos="left", size=FINE)
    p.text(-83.5, 13.4, "turn, 16 km", "#C2410C", pos="right", size=FINE)
    p.show("the turn over Alaska, 9.4 km", (-19, 11.4), turn[1] + 1.2, tip + 0.03, pos="right", size=FINE)


@figure("e2-03-lab-stairs", size=(FULL, 3.3), kind="graph",
        alt="Left a graph: pressure from 1005.5 to 1008.5 hPa against the height from 0 to 24 metres, with open rings for nine readings on the way up and nine on the way down, and a falling line through their means. Right an empty field of squared paper for your own points.")
def stairs(c):
    page(c, FULL, 3.3)
    z = [2.8 * k for k in range(9)]
    up = (1008.36, 1008.08, 1007.71, 1007.40, 1007.06, 1006.69, 1006.31, 1005.95, 1005.66)
    down = (1008.20, 1007.84, 1007.51, 1007.26, 1006.92, 1006.60, 1006.29, 1005.95, 1005.63)
    mean = [(a + b) / 2 for a, b in zip(up, down, strict=True)]
    slope, start = np.polyfit(z, mean, 1)
    assert abs(slope + 0.118) < 0.001
    p = Plot(c, (1.6, 1.3, 7.7, 7.3), (0, 24), (1005.5, 1008.5))
    p.axes(range(0, 25, 4), np.arange(1005.5, 1008.6, 0.5), "height, m", "pressure, hPa", fy="{:.1f}")
    p.points([0, 24], [start, start + 24 * slope], COMPUTED, 1.6)
    p.dots(z, up, 2.8, STUFF, hollow=True)
    p.dots(z, down, 2.8, "#1D4ED8", hollow=True)
    for y, ink, said in ((6.9, STUFF, "up"), (6.4, "#1D4ED8", "down")):
        c.point((5.9, y), color=ink, r=2.8, hollow=True)
        words(c, 6.15, y, said, ink, pos="right")
    words(c, 2.0, 2.3, "0.118 hPa for", COMPUTED, pos="right")
    words(c, 2.0, 1.8, "each metre", COMPUTED, pos="right")
    x0, y0, step = 8.5, 1.3, 0.4
    for k in range(13):
        c.segment((x0 + step * k * 4.6 / 4.8, y0), (x0 + step * k * 4.6 / 4.8, y0 + 6.0), color=tint(GREY, 0.5), width=0.5)
    for k in range(16):
        c.segment((x0, y0 + step * k), (x0 + 4.6, y0 + step * k), color=tint(GREY, 0.5), width=0.5)
    c.path([(x0, y0 + 6.0), (x0, y0), (x0 + 4.6, y0)], color=INK, width=1.0)
    words(c, x0 + 2.3, y0 + 6.3, "your own points")
    words(c, x0 + 2.3, y0 - 0.45, "height, m")


@figure("e2-03-problem-balloon", size=(FULL, 3.6), kind="graph",
        alt="Pressure on a scale of powers of ten from 10 to 1000 hPa against height from 0 to 30 kilometres. The dots of the balloon of Hilo lie nearly on a straight line, from 1015 hPa at the ground to about 12 hPa at 30 kilometres. A broken line stands at 3.4 kilometres.")
def balloon(c):
    page(c, FULL, 3.6)
    p = Plot(c, (1.6, 1.3, 12.9, 8.3), (0, 31), (1, 3.08))
    for k in (1, 2):
        for m in range(1, 10):
            p.level(k + math.log10(m), color=tint(GREY, 0.45 if m == 1 else 0.75), width=0.5 if m == 1 else 0.4, dash="solid")
    p.level(3, color=tint(GREY, 0.45), width=0.5, dash="solid")
    for x in range(1, 31):
        p.upright(x, color=tint(GREY, 0.75), width=0.4, dash="solid")
    ticks = [1, math.log10(20), math.log10(50), 2, 2 + math.log10(2), 2 + math.log10(5), 3]
    p.axes(range(0, 31, 5), ticks, "height, km", "pressure, hPa", fy=lambda v: f"{10 ** v:.0f}")
    data = sounding("hilo")
    p.dots([z for z, _, _, _ in data if z <= 31], [math.log10(q) for z, _, q, _ in data if z <= 31], 1.4, INK)
    p.upright(3.397, color=STUFF, width=1.3)
    p.text(3.7, 1.25, "the observatory", STUFF, pos="right", size=FINE, halo=True)


@figure("e2-03-problem-two-gases", size=(FULL, 2.9), kind="particles",
        alt="Two columns with 24 open and 24 filled circles each. Left: the filled ones, the heavy gas, lie crowded at the bottom, and the open ones reach high. Right: open and filled ones thin out in the same way and are mixed at each height.")
def two_gases(c):
    page(c, FULL, 2.9)
    for x0, said, scales in ((1.4, "each has a height of its own", (3.1, 1.15)), (7.6, "both have the same height", (2.2, 2.2))):
        c.path([(x0, 6.75), (x0, 1.0), (x0 + 4.4, 1.0), (x0 + 4.4, 6.75)], color=INK, width=1.0)
        n = 24
        z = sorted([(-s * math.log(1 - (k + 0.35 + 0.3 * g) / n * 0.86) * 0.94, g) for g, s in enumerate(scales) for k in range(n)])
        put = []
        rng = np.random.default_rng(4)
        for h, g in z:
            u = max(rng.uniform(0.2, 4.2, 80), key=lambda a, h=h: min([math.hypot(a - q[0], h - q[1]) for q in put[-20:]] or [9]))
            put.append((u, h))
            c.point((x0 + u, 1.15 + h), color=INK if g else AIR, r=3.0, hollow=not g)
        words(c, x0 + 2.2, 0.5, said)
    c.point((0.45, 7.1), color=AIR, r=3.0, hollow=True)
    words(c, 0.7, 7.1, "light gas", AIR, pos="right", size=FINE)
    c.point((2.9, 7.1), color=INK, r=3.0)
    words(c, 3.15, 7.1, "heavy gas", pos="right", size=FINE)


@figure("e2-03-mixes-or-lies", size=(FULL, 3.2), kind="story",
        alt="Two panels. Left cold air lies above warm air: a parcel of 20 degrees is pushed up, comes to 19.0 degrees, the air around it has 18.8, and an arrow leads on upward. Right warm air lies above: the parcel has 19.0 degrees, the air around it 21, and an arrow leads back down.")
def mixes(c):
    page(c, FULL, 3.2)
    warm, cold = "#FCD9B6", "#CFE3F5"
    for x0, title, low, high, out, side in ((0.3, "cold above: it mixes", warm, cold, "18.8", 1), (7.0, "warm above: it lies still", cold, warm, "21.0", -1)):
        n = 24
        for k in range(n):
            mix = k / (n - 1)
            rgb = "#" + "".join(f"{round(int(low[i:i + 2], 16) * (1 - mix) + int(high[i:i + 2], 16) * mix):02X}" for i in (1, 3, 5))
            y = 0.75 + 5.9 * k / n
            c.polygon([(x0, y), (x0 + 6.1, y), (x0 + 6.1, y + 5.9 / n), (x0, y + 5.9 / n)], fill=rgb, color=rgb, width=0.3, layer=BACK)
        ground(c, x0, x0 + 6.1, 0.75)
        words(c, x0 + 3.05, 7.2, rf"\textbf{{{title}}}")
        x = x0 + 2.0
        c.circle((x, 1.75), 0.62, color=INK, fill="white", width=1.4)
        words(c, x, 1.75, "20.0 °C", size=FINE)
        c.circle((x, 4.0), 0.72, color=INK, fill="white", width=1.4, dash="dashed")
        words(c, x, 4.0, "19.0 °C", size=FINE)
        c.arrow((x, 2.42), (x, 3.22), color=GREY, width=1.6)
        words(c, x + 0.2, 2.8, "pushed up by 100 m", GREY, pos="right", size=FINE)
        words(c, x + 1.0, 4.2, f"around it {out} °C", pos="right", size=FINE)
        words(c, x + 1.0, 1.75, "around it 20.0 °C", pos="right", size=FINE)
        if side > 0:
            c.arrow((x, 4.8), (x, 6.25), color=STUFF, width=2.4)
            words(c, x + 0.25, 5.5, "lighter: it goes on", STUFF, pos="right")
        else:
            c.path([(x - 0.8, 3.9), (x - 1.25, 3.3), (x - 1.25, 2.4), (x - 0.72, 1.95)], color=STUFF, width=2.4, arrow="->", smooth=True)
            words(c, x + 0.25, 5.5, "heavier: it sinks back", STUFF, pos="right")
