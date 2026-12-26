"""E2, Chapter 4: graphs of the layer. The measured mean layer, the light that gets through, and the layer of the four reactions."""

from _e2_04 import (
    AIR,
    BACK,
    COMPUTED,
    DU,
    FINE,
    FULL,
    GREY,
    INK,
    LIGHT,
    STUFF,
    Plot,
    at_height,
    chapman,
    figure,
    light,
    math,
    mix,
    np,
    page,
    rows,
    standard_air,
    ten,
    tint,
    words,
)

EXAMPLE = (16, 20, 24, 28, 32, 36, 40)                    # the heights of the table of ex:ozn-chapman, km


def grid(p, xs=(), ys=()):
    for x in xs:
        p.upright(x, color=tint(GREY, 0.78), width=0.4, dash="solid")
    for y in ys:
        p.level(y, color=tint(GREY, 0.78), width=0.4, dash="solid")


@figure("e2-04-look-here-first", size=(FULL, 2.9), kind="graph",
        alt="Two graphs beside each other with the height from 0 to 50 km. Left the ozone in a cubic centimetre: little near the ground, one hill at 22 km with almost 5 million million molecules, next to nothing at 50 km. Right all molecules of the air: the most at the ground, and fewer and fewer with the height, without a hill.")
def look(c):
    page(c, FULL, 2.9)
    data = rows("E2/ozone-light/extract/profile.csv")
    z = np.array([float(r["height_km"]) for r in data])
    n = np.array([float(r["ozone_per_m3"]) for r in data]) / 1e18
    p = Plot(c, (1.4, 1.3, 7.4, 6.6), (0, 6), (0, 50))
    grid(p, ys=range(10, 51, 10))
    p.axes(range(6), range(0, 51, 10), "ozone, $10^{12}$ molecules in 1 cm$^3$", "height, km")
    keep = z <= 50
    x0, y0 = p.at(0, z[0])
    pts = [p.at(a, b) for a, b in zip(n[keep], z[keep], strict=True)]
    c.polygon([(x0, y0), *pts, p.at(0, 50)], fill=tint(STUFF, 0.86), color=None, layer=BACK)
    p.points(n[keep], z[keep], STUFF, 1.8)
    p.text(5.0, 22, "one hill,", pos="right", size=FINE)
    p.text(5.0, 19, "at 22 km", pos="right", size=FINE)
    p.text(2.3, 44.5, "ozone", STUFF)
    q = Plot(c, (8.6, 1.3, 13.0, 6.6), (0, 27), (0, 50))
    grid(q, ys=range(10, 51, 10))
    q.axes((0, 10, 20), range(0, 51, 10), "all molecules, $10^{18}$ in 1 cm$^3$", fy=lambda v: "")
    h = np.arange(0, 50.1, 0.5)
    air = np.array([standard_air(a)[1] / (1.380649e-23 * standard_air(a)[0]) * 1e-24 for a in h])
    c.polygon([q.at(0, 0), *[q.at(a, b) for a, b in zip(air, h, strict=True)], q.at(0, 50)], fill=tint(AIR, 0.82), color=None, layer=BACK)
    q.points(air, h, AIR, 1.8)
    q.text(13.5, 44.5, "the air itself", AIR)
    q.text(13, 12, "a pile", pos="right", size=FINE)
    q.text(13, 9, "at the bottom", pos="right", size=FINE)


@figure("e2-04-which-light-stops", size=(FULL, 3.0), kind="graph",
        alt="Share of the light that gets through against the wavelength from 250 to 350 nm. With 300 DU the curve is zero up to 290 nm, 23 percent at 305 nm and nearly 100 percent at 340 nm. With 100 DU it rises earlier and is 61 percent at 305 nm. Bands are named UV-C below 280, UV-B from 280 to 315 and UV-A above.")
def through(c):
    page(c, FULL, 3.0)
    a, b, _, _, _, warm = light()
    mid = (a + b) / 2
    keep = (mid > 249) & (mid < 352)
    p = Plot(c, (1.5, 1.35, 13.0, 6.3), (250, 350), (0, 100))
    p.axes(range(250, 351, 10), range(0, 101, 25), "wavelength, nm", "share that gets through, percent")
    for x0, x1, name, k in ((250, 280, "UV-C", 0.72), (280, 315, "UV-B", 0.84), (315, 350, "UV-A", 0.93)):
        u, v = p.at(x0, 0)[0], p.at(x1, 0)[0]
        c.polygon([(u, 1.35), (v, 1.35), (v, 6.3), (u, 6.3)], fill=tint(LIGHT, k), color=None, layer=BACK)
        words(c, (u + v) / 2 + (0.6 if x0 == 315 else 0), 5.55, name, LIGHT)
    for amount, colour, dash in ((300, COMPUTED, "solid"), (100, STUFF, "solid")):
        p.points(mid[keep], 100 * np.exp(-warm[keep] * amount * DU), colour, 1.8, dash)
    k = int(np.argmin(np.abs(mid - 305.3)))
    for amount, colour, side in ((300, COMPUTED, "right"), (100, STUFF, "left")):
        y = 100 * math.exp(-warm[k] * amount * DU)
        p.dots([mid[k]], [y], 2.6, colour)
        p.text(mid[k] + (1.3 if side == "right" else -1.3), y, f"{y:.0f} \\%", colour, pos=side, size=FINE)
    p.text(311.5, 33, "300 DU", COMPUTED, pos="right")
    p.text(299.5, 45, "100 DU", STUFF, pos="left")
    p.text(265, 12, "nothing gets through", INK, size=FINE)


@figure("e2-04-two-hands-of-height", size=(FULL, 3.3), kind="graph",
        alt="Three curves against the height from 14 to 40 km, each as a share of its largest value. The hand of the light rises from zero at the bottom to one at the top. The hand of the air is one at the bottom and falls to nearly zero at the top. Their product, ozone, has one hill at 24 km.")
def hands(c):
    page(c, FULL, 3.3)
    x = chapman()
    x = x[(x[:, 0] > 13.9) & (x[:, 0] < 40.1)]
    z, n, air = x[:, 0], x[:, 1], x[:, 2]
    bright, dense = np.sqrt(x[:, 3] / x[:, 4]), 0.2095 * air * np.sqrt(x[:, 5] * air / x[:, 6])
    p = Plot(c, (1.6, 1.35, 9.6, 7.3), (0, 1.04), (14, 40))
    grid(p, ys=range(20, 41, 10))
    p.axes((0, 0.25, 0.5, 0.75, 1), range(15, 41, 5), "share of its own largest value", "height, km")
    p.points(bright / bright.max(), z, LIGHT, 1.6)
    p.points(dense / dense.max(), z, AIR, 1.6)
    c.polygon([p.at(0, z[0]), p.at(0, z[-1]), *[p.at(a, b) for a, b in reversed(list(zip(n / n.max(), z, strict=True)))]], fill=tint(STUFF, 0.86), color=None, layer=BACK)
    p.points(n / n.max(), z, STUFF, 2.0)
    top = z[int(n.argmax())]
    p.dots([1], [top], 2.8, STUFF)
    words(c, 9.9, 6.55, "the hand of the light", LIGHT, pos="right")
    words(c, 9.9, 6.1, "comes from above", LIGHT, pos="right", size=FINE)
    y = p.at(0, top)[1]
    words(c, 9.9, y + 0.2, "ozone", STUFF, pos="right")
    words(c, 9.9, y - 0.25, f"hill at {top:.0f} km", STUFF, pos="right", size=FINE)
    words(c, 9.9, 2.1, "the hand of the air", AIR, pos="right")
    words(c, 9.9, 1.65, "comes from below", AIR, pos="right", size=FINE)
    c.segment(p.at(0.93, 14.9), (9.8, 2.0), color="muted", width=0.6)


@figure("e2-04-layer-from-four-numbers", size=(FULL, 3.1), kind="graph",
        alt="Ozone in a cubic centimetre against the height from 10 to 50 km, computed with the four reactions. The line has one hill of 8.8 million million molecules at 24 km. Seven crosses lie on it, at 16, 20, 24, 28, 32, 36 and 40 km.")
def layer(c):
    page(c, FULL, 3.1)
    x = chapman()
    k = (x[:, 0] > 9.9) & (x[:, 0] < 50.1)
    p = Plot(c, (1.6, 1.35, 12.9, 6.85), (0, 12), (10, 50))
    grid(p, ys=range(20, 51, 10))
    p.axes(range(0, 13, 2), range(10, 51, 10), "ozone, $10^{12}$ molecules in 1 cm$^3$", "height, km")
    p.points(x[k, 1] / 1e12, x[k, 0], COMPUTED, 1.7)
    for h in EXAMPLE:
        n = at_height(x, h)[1] / 1e12
        u, v = p.at(n, h)
        for s in (-1, 1):
            c.segment((u - 0.11, v - 0.11 * s), (u + 0.11, v + 0.11 * s), color=INK, width=1.3)
        p.text(n + 0.28, h + (0.9 if h > 24 else -0.9 if h < 24 else 0), f"{h} km" if h != 24 else r"24 km: $8.8\times10^{12}$", STUFF if h == 24 else INK, pos="right", size=FINE)


@figure("e2-04-sun-stronger-air-thinner", size=(FULL, 3.1), kind="graph",
        alt="Two layers against the height from 10 to 50 km. With the sun overhead the hill has 10 million million molecules in a cubic centimetre at 24 km, 771 DU in all. With the sun 30 degrees over the horizon it is half as large and higher up, at 29 km, 343 DU in all.")
def slide(c):
    page(c, FULL, 3.1)
    p = Plot(c, (1.6, 1.35, 12.9, 6.85), (0, 14), (10, 50))
    grid(p, ys=range(20, 51, 10))
    p.axes(range(0, 13, 2), range(10, 51, 10), "ozone, $10^{12}$ molecules in 1 cm$^3$", "height, km")
    for high, colour, said, dx, dy in ((90, STUFF, "sun overhead", 0.3, 0.8), (30, COMPUTED, r"sun 30$^\circ$ over the horizon", 0.5, 4.5)):
        x = chapman(high)
        k = (x[:, 0] > 9.9) & (x[:, 0] < 50.1)
        p.points(x[k, 1] / 1e12, x[k, 0], colour, 1.8)
        i = int(x[:, 1].argmax())
        n, z = x[i, 1] / 1e12, x[i, 0]
        p.dots([n], [z], 2.8, colour)
        if high == 90:
            p.text(n + dx, z + dy, said, colour, pos="right")
            p.text(n + dx, z + dy - 3.0, f"hill at {z:.0f} km", colour, pos="right", size=FINE)
        else:
            p.text(6.4, 40.5, said, colour, pos="right")
            p.text(6.4, 37.5, f"hill at {z:.0f} km", colour, pos="right", size=FINE)
            c.segment(p.at(n + 0.15, z + 0.6), p.at(6.2, 38.8), color="muted", width=0.7)


LATITUDES = {0: 616, 10: 606, 20: 574, 30: 522, 40: 452, 50: 369, 60: 276}      # DU; the same calculation as `chapman`, but with the sun of twelve months at each latitude
BELTS = ((0, 10, "10S-10N_DU"), (10, 30, "10N-30N_DU"), (30, 60, "30N-60N_DU"), (60, 90, "60N-90N_DU"))


@figure("e2-04-twice-too-much", size=(FULL, 3.0), kind="graph",
        alt="The ozone column against the latitude from the equator to the north pole. The computed line falls from 616 DU at the equator to 276 at 60 degrees. The measured bars of 2024 rise from 257 DU at the equator to 272, 339 and 377 near the pole. The two cross at about 53 degrees.")
def twice(c):
    page(c, FULL, 3.0)
    year = next(r for r in rows("E2/ozone-watch/extract/belts-by-year.csv") if r["year"] == "2024")
    p = Plot(c, (1.7, 1.35, 12.9, 6.6), (0, 90), (0, 700))
    p.axes((0, 10, 30, 60, 90), range(0, 701, 100), "degrees north of the equator", "ozone column, DU")
    for a, b, key in BELTS:
        v = float(year[key])
        (x0, y0), (x1, y1) = p.at(a + 0.6, 0), p.at(b - 0.6, v)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=mix(INK_GREY, 0.45), color=INK, width=0.8, layer=BACK)
        words(c, (x0 + x1) / 2, y0 + 0.45, f"{v:.0f}", size=FINE)
    lat = list(LATITUDES)
    p.points(lat, [LATITUDES[k] for k in lat], COMPUTED, 2.0, layer=2)
    p.text(24, 620, "the four reactions", COMPUTED, pos="right")
    p.text(62, 430, "measured, 2024", INK, pos="right")
    (x, a), (_, b) = p.at(5, 270), p.at(5, 595)
    c.arrow((x, a), (x, b), color=STUFF, width=1.2, both=True)
    p.text(6.6, 420, "too much", STUFF, pos="right", halo=True)


INK_GREY = "#6B7280"


@figure("e2-04-check-hill", size=(FULL, 2.8), kind="graph",
        alt="Two curves of ozone against the height from 10 to 50 km. P has its hill at 24 km with 8.8 million million molecules. Q is smaller everywhere at the hill and above it, and its hill is a little lower down, at 22 km.")
def hill(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.6, 1.35, 12.9, 6.2), (0, 12), (10, 50))
    grid(p, ys=range(15, 51, 5), xs=range(2, 13, 2))
    p.axes(range(0, 13, 2), range(10, 51, 10), "ozone, $10^{12}$ molecules in 1 cm$^3$", "height, km")
    for hard, colour, name, h in ((1.0, STUFF, "P", 30), (0.25, COMPUTED, "Q", 34)):
        x = chapman(None, hard)
        k = (x[:, 0] > 9.9) & (x[:, 0] < 50.1)
        p.points(x[k, 1] / 1e12, x[k, 0], colour, 1.8)
        n = at_height(x, h)[1] / 1e12
        p.text(n + (0.3 if name == "P" else -0.35), h + (1.2 if name == "P" else -1.0), rf"\textbf{{{name}}}", colour, pos="right" if name == "P" else "left")


@figure("e2-04-problem-o-to-o3", size=(FULL, 2.9), kind="graph",
        alt="The number of single oxygen atoms for each ozone molecule on a scale of powers of ten, against the height from 15 to 45 km. The line rises from about 10 to the minus 7.5 at 15 km through 2 times 10 to the minus 7 at 20 km and 6 times 10 to the minus 6 at 30 km to 4 times 10 to the minus 4 at 40 km.")
def atoms(c):
    page(c, FULL, 2.9)
    x = chapman()
    x = x[(x[:, 0] > 14.9) & (x[:, 0] < 45.1)]
    ratio = np.log10(x[:, 4] / (x[:, 5] * 0.2095 * x[:, 2] ** 2))
    p = Plot(c, (1.6, 1.35, 12.9, 6.4), (-8, -2), (15, 45))
    grid(p, xs=range(-7, -1), ys=range(20, 46, 5))
    for k in range(-8, -2):
        p.upright(k + math.log10(3), color=tint(GREY, 0.88), width=0.4, dash="solid")
    p.axes(range(-8, -1), range(15, 46, 5), "single oxygen atoms for each ozone molecule", "height, km", fx=lambda v: ten(round(v)))
    p.points(ratio, x[:, 0], COMPUTED, 1.8)
    p.dots([float(at) for at in np.interp([20, 30, 40], x[::-1, 0], ratio[::-1])], [20, 30, 40], 2.6, STUFF)
    p.text(-7.9, 43.3, "the thin grey lines between the powers stand at 3", GREY, pos="right", size=FINE)
