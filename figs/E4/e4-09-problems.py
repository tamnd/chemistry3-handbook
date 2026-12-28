"""E4, Chapter 9, the figures of the problems: twelve grains, a slope for one year, the rate against the temperature, two springs, a hill from above, and two loops."""

import math

# names
from _e4_wea import AIR, BLUE, CLAY, FULL, GREY, KFS, LINE, METAL, MUSC, PLAG, QUARTZ, RIGHT, ROCK, W, WRONG, BACK, FILL, MARK, arrow, card, cloud, drop, faster, figure, grain, grid, life, mark, page, panel, says, soft, tint, words
# end


@figure("e4-09-problem-who-is-left", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four columns of grains of 0.1, 1 and 3 millimetres. Andesine lasts 34,000 years, K-feldspar 280,000, muscovite 2.8 million and quartz 15 million years, each for the grain of 1 millimetre.")
def twelve(c):
    page(c, FULL, 2.2)
    for y, r, t in ((4.75, 0.52, "3 mm"), (3.6, 0.34, "1 mm"), (2.75, 0.14, "0.1 mm")):
        words(c, 1.6, y, t, pos="left")
    for k, (m, name, colour, t, v) in enumerate((("andesine", "andesine", PLAG, "34,000 years", 34000), ("K-feldspar", "K-feldspar", KFS, "280,000 years", 280000), ("muscovite", "muscovite", MUSC, "2.8 million years", 2.8e6), ("quartz-fast", "quartz", QUARTZ, "15 million years", 15e6))):
        assert abs(life(m) / v - 1) < 0.025
        x = 3.1 + 2.95 * k
        for y, r in ((4.75, 0.52), (3.6, 0.34), (2.75, 0.14)):
            grain(c, x, y, r, colour, turn=0.7 * k + r)
        words(c, x, 1.95, r"\textbf{" + name + "}")
        words(c, x, 1.45, t)
    says(c, W - 0.2, 0.45, "computed lives, for 1 mm")


@figure("e4-09-problem-slope-in-a-year", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A block of ground with a face of one square metre. 1.0 metre of rain and snow falls on it, 0.5 metre goes back to the air, and 0.5 metre runs through the ground to a spring.")
def year(c):
    page(c, FULL, 2.6)
    x0, x1, y0, y1, dx, dy = 4.2, 8.2, 1.1, 2.9, 1.3, 0.7
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=LINE, width=1.0, fill=tint(GREY, 0.7), layer=BACK)
    c.path([(x0, y1 - 0.6), (x1, y1 - 0.6), (x1, y1), (x0, y1)], closed=True, color=None, width=0, fill=tint(CLAY, 0.4), layer=BACK)
    c.path([(x1, y0), (x1 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1, y1)], closed=True, color=LINE, width=1.0, fill=tint(GREY, 0.55), layer=BACK)
    c.path([(x0, y1), (x1, y1), (x1 + dx, y1 + dy), (x0 + dx, y1 + dy)], closed=True, color=LINE, width=1.0, fill=tint("#5F8A2E", 0.65), layer=FILL)
    words(c, (x0 + x1 + dx) / 2, y1 + dy / 2, r"1 $\mathrm{m^2}$", gap=0)
    cloud(c, 5.0, 6.0, 0.8)
    arrow(c, 5.5, 5.5, 5.5, 3.45, colour=BLUE, width=3.6)
    words(c, 4.9, 4.7, ["1.0 m of rain", "and snow"], pos="left")
    arrow(c, 8.6, 3.45, 8.6, 5.3, colour=AIR)
    words(c, 8.95, 4.7, ["0.5 m goes back", "to the air"], pos="right")
    c.path(soft([(7.0, 2.7), (7.1, 1.9), (8.4, 1.75), (10.4, 1.5)]), arrow="->", color=BLUE, width=2.2, layer=MARK)
    words(c, 10.55, 1.5, ["0.5 m runs through", "the ground"], pos="right")
    words(c, 6.0, 1.45, "granite", gap=0)
    says(c, 3.9, 0.45, "not measured, guesses")


@figure("e4-09-problem-five-degrees", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The rate of andesine against the temperature from 0 to 30 degrees Celsius, on a scale with powers of ten and lines for 1 to 9. The line rises and looks nearly straight. Points stand at 10, 15, 20 and 25 degrees.")
def five(c):
    page(c, FULL, 2.8)
    x0, y0, x1, y1 = 2.4, 1.3, W - 1.0, 5.9
    k25 = 10 ** ROCK["andesine"]["log_neutral"]
    lo, hi = math.log10(3e-13), math.log10(1e-11)

    def at(t, k):
        return x0 + (x1 - x0) * t / 30, y0 + (y1 - y0) * (math.log10(k) - lo) / (hi - lo)

    for p in (-13, -12):
        for d in range(1, 11):
            v = d * 10**p
            if 3e-13 <= v <= 1.0001e-11:
                c.segment((x0, at(0, v)[1]), (x1, at(0, v)[1]), color="light", width=1.0 if d in (1, 10) else 0.6, layer=BACK)
                if d in (1, 2, 3, 5) or (p == -12 and d == 10):
                    words(c, x0 - 0.1, at(0, v)[1], rf"${d if d < 10 else 1} \times 10^{{{p if d < 10 else p + 1}}}$", pos="left", gap=1.5)
    for t in range(0, 31, 5):
        c.segment((at(t, 1e-12)[0], y0), (at(t, 1e-12)[0], y1), color="light", width=0.6, layer=BACK)
        words(c, at(t, 1e-12)[0], y0 - 0.32, str(t))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    words(c, (x0 + x1) / 2, y0 - 0.8, "temperature in °C", colour="mutedtext")
    words(c, x0 - 0.25, y1 + 0.6, r"rate in mol for each $\mathrm{m^2}$ and second", pos="right", colour="mutedtext")
    c.path([at(t / 2, k25 * faster(57.4, t / 2, 25)) for t in range(61)], color=PLAG, width=2.2)
    for t in (10, 15, 20, 25):
        mark(c, *at(t, k25 * faster(57.4, t, 25)))
    says(c, W - 0.2, 0.45, "computed")


HEAD = (r"$\mathrm{Ca^{2+}}$", r"$\mathrm{Mg^{2+}}$", r"$\mathrm{Na^+}$", r"$\mathrm{K^+}$", r"$\mathrm{Cl^-}$", r"$\mathrm{SO_4^{2-}}$", r"$\mathrm{SiO_2}$", r"$\mathrm{HCO_3^-}$")


@figure("e4-09-problem-two-springs", size=(FULL, 1.4), aspect="auto", kind="drawing",
        alt="A table of two waters. P has 1500 calcium, 100 magnesium, 50 sodium, 10 potassium, 20 chloride, 20 sulfate, 80 silica and 3200 hydrogencarbonate. Q has 60, 20, 140, 20, 20, 10, 260 and 280.")
def pair(c):
    page(c, FULL, 1.4)
    p, q = (1500, 100, 50, 10, 20, 20, 80, 3200), (60, 20, 140, 20, 20, 10, 260, 280)
    for ca, mg, na, k, cl, so4, _, hco3 in (p, q):
        assert 2 * ca + 2 * mg + na + k == cl + 2 * so4 + hco3
    rows = [("spring", *HEAD), (r"\textit{P}", *(str(v) for v in p)), (r"\textit{Q}", *(str(v) for v in q))]
    grid(c, 0.2, 2.54 * 1.4 - 0.2, (1.7, 1.45, 1.4, 1.3, 1.3, 1.3, 1.4, 1.5, 1.6), rows, height=0.82, bold=False, left=())
    says(c, W - 0.2, 0.4, "invented")


@figure("e4-09-problem-three-springs", size=(FULL, 3.0), aspect="auto", kind="map",
        alt="A hill from above with rings of equal height. Water runs from the summit outwards to spring U in the west, V in the south and W in the east. Place 1 lies on the way to U, place 2 on the way to V, place 4 on the way to W, and place 3 in the north on no way to a spring. A table gives the waters.")
def three(c):
    page(c, FULL, 3.0)
    cx, cy = 3.75, 4.1
    for r, s in ((3.3, 0.93), (2.3, 0.86), (1.25, 0.78)):
        c.path(soft([(cx + r * 1.0 * math.cos(a) * (1 + 0.06 * math.sin(3 * a)), cy + r * 0.95 * math.sin(a)) for a in [2 * math.pi * k / 18 for k in range(18)]], closed=True, times=2), closed=True, color=LINE, width=0.8, fill=tint(GREY, s), layer=BACK)
    words(c, cx, cy + 0.02, "summit", gap=0)
    for a, name, place, d in ((180, "U", "1", 0.0), (-90, "V", "2", 0.0), (0, "W", "4", 0.0), (90, None, "3", 0.0)):
        u, v = math.cos(math.radians(a)), 0.95 * math.sin(math.radians(a))
        for turn in (-16, 0, 16) if name else (-22, 0, 22):
            u1, v1 = math.cos(math.radians(a + turn)), 0.95 * math.sin(math.radians(a + turn))
            end = (cx + 2.85 * u, cy + 2.85 * v) if name else (cx + 2.9 * u1, cy + 2.9 * v1)
            if turn == 0 and name:
                pts = [(cx + 0.95 * u, cy + 0.6 * v), (cx + 1.45 * u, cy + 1.45 * v)]
                c.path(pts, color=BLUE, width=1.6)
                c.path([(cx + 2.1 * u, cy + 2.1 * v), end], arrow="->", color=BLUE, width=1.6)
            elif name:
                c.path(soft([(cx + 1.1 * u1, cy + 1.0 * v1), (cx + 2.0 * math.cos(math.radians(a + 1.35 * turn)), cy + 1.9 * math.sin(math.radians(a + 1.35 * turn))), end]), arrow="->", color=BLUE, width=1.6)
            elif turn:
                c.path([(cx + 1.0 * u1, cy + 0.95 * v1), end], arrow="->", color=BLUE, width=1.6)
        c.circle((cx + 1.78 * u, cy + 1.78 * v), 0.24, fill="#FFFFFF", color=WRONG, width=1.4, layer=MARK)
        words(c, cx + 1.78 * u, cy + 1.78 * v, place, gap=0)
        if name:
            drop(c, cx + 3.1 * u, cy + 3.1 * v, 0.13, layer=MARK)
            words(c, cx + (3.5 * u if place != "2" else 0.45), cy + 3.15 * v, r"\textit{" + name + "}", gap=0)
    data = {"U": (70, 125, 255, 295), "V": (640, 128, 250, 1438), "W": (120, 230, 390, 500)}
    assert all(h == 2 * ca + na + 30 for ca, na, _, h in data.values())
    rows = [(None, r"$\mathrm{Ca^{2+}}$", r"$\mathrm{Na^+}$", r"$\mathrm{SiO_2}$", r"$\mathrm{HCO_3^-}$"), *((r"\textit{" + n + "}", *(str(v) for v in r)) for n, r in data.items())]
    grid(c, 7.75, 5.7, (0.6, 1.15, 1.15, 1.2, 1.4), rows, height=0.75, bold=False, left=())
    words(c, 7.75, 2.2, ["Circles 1 to 4: places", "for the lens"], pos="right", colour="mutedtext")
    says(c, W - 0.2, 0.45, "invented")


@figure("e4-09-problem-wrong-sign", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two loops of three cards: carbon dioxide, warmth and weathering. On the left the arrows have the signs plus, plus and minus. On the right the three circles for the signs are empty.")
def wrong(c):
    page(c, FULL, 2.5)
    for x0, title, signs in ((0.2, "warm: weathering is faster", "++-"), (6.9, "warm: weathering is slower", None)):
        panel(c, x0, 0.2, x0 + 6.35, 6.15, r"\textbf{" + title + "}")
        card(c, x0 + 0.3, 3.7, x0 + 2.3, 4.7, [r"$\mathrm{CO_2}$"], colour=AIR)
        card(c, x0 + 4.05, 3.7, x0 + 6.05, 4.7, ["warmth"], colour="#B45309")
        card(c, x0 + 1.95, 0.6, x0 + 4.4, 1.6, ["weathering"], colour=PLAG)
        for k, (a, b, m) in enumerate((((2.4, 4.2), (3.95, 4.2), (3.17, 4.7)), ((4.85, 3.6), (3.75, 1.7), (4.75, 2.55)), ((2.6, 1.7), (1.5, 3.6), (1.6, 2.55)))):
            arrow(c, x0 + a[0], a[1], x0 + b[0], b[1], colour=LINE)
            x, y = x0 + m[0], m[1]
            if signs is None:
                c.circle((x, y), 0.26, fill="#FFFFFF", color=METAL, width=1.2, layer=MARK)
                continue
            colour = RIGHT if signs[k] == "+" else WRONG
            c.circle((x, y), 0.26, fill=tint(colour, 0.85), color=colour, width=1.2, layer=MARK)
            c.segment((x - 0.13, y), (x + 0.13, y), color=colour, width=2.0, layer=MARK)
            if signs[k] == "+":
                c.segment((x, y - 0.13), (x, y + 0.13), color=colour, width=2.0, layer=MARK)
