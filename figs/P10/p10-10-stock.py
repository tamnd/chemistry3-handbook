"""P10, Chapter 10: the stock of something that is made and that decays. All curves are models with the equation of the chapter."""

from _p10_mkn import BACK, BETA, DAUGHTER, FILL, FULL, GREY, INK, MARK, MOTHER, PALE, WATER, Plot, figure, heap, lines, math, neutron, np, page, proton, rect, tint, way, words

ORANGE = DAUGHTER


@figure("p10-10-carbon-from-the-sky", size=(FULL, 3.5), aspect="auto", kind="story",
        alt="Four steps from above to below. A fast particle from space breaks a nucleus high in the air and a neutron comes free. The neutron meets nitrogen-14, a proton leaves, and carbon-14 stays. The carbon-14 joins two oxygen atoms and becomes carbon dioxide. A plant on the ground takes it up.")
def sky(c):
    """P10, Chapter 10, fig:mkn-sky. Schematic, with nuclei drawn as heaps."""
    page(c, FULL, 3.5)
    for k, shade in enumerate((0.72, 0.8, 0.87, 0.93)):
        rect(c, 0, 1.0 + 1.98 * (3 - k), 13.46, 1.0 + 1.98 * (4 - k), color=tint(WATER, shade), fill=tint(WATER, shade), width=0.1, layer=BACK)
    rect(c, 0, 0, 13.46, 1.0, color="#D9C7A6", fill="#D9C7A6", width=0.1, layer=BACK)
    way(c, (0.7, 8.7), (3.0, 7.75), color=INK, width=2.0)
    words(c, 0.4, 7.7, "a fast particle", pos="right")
    words(c, 0.4, 7.25, "from space", pos="right")
    for u, v, z, n in ((3.6, 7.85, 2, 3), (4.35, 7.2, 3, 2), (4.25, 8.35, 2, 1)):
        heap(c, u, v, z, n, 0.13)
    words(c, 5.0, 8.3, "a broken nucleus", pos="right")
    way(c, (4.7, 7.6), (6.3, 6.5), color=GREY, width=1.4)
    neutron(c, 6.5, 6.35, 0.15)
    words(c, 6.2, 7.35, "a neutron comes free", pos="right")
    way(c, (6.7, 6.2), (7.5, 5.6), color=GREY, width=1.4)
    heap(c, 8.15, 5.1, 7, 7, 0.14)
    words(c, 7.4, 4.7, "nitrogen-14", pos="left")
    way(c, (8.9, 5.1), (10.0, 5.1), color=INK, width=1.6)
    heap(c, 10.75, 5.1, 6, 8, 0.14)
    words(c, 11.4, 4.7, "carbon-14", pos="right")
    way(c, (11.2, 5.55), (12.2, 6.3), color=GREY, width=1.2)
    proton(c, 12.35, 6.42, 0.15)
    words(c, 12.35, 6.85, "a proton leaves")
    way(c, (10.75, 4.35), (10.75, 3.45), color=INK, width=1.6)
    for u in (-0.52, 0.52):
        c.circle((10.75 + u, 2.95), 0.33, color="#8F2F2F", fill="#E8A5A5", width=1.1, layer=FILL)
        words(c, 10.75 + u, 2.95, "O")
    c.circle((10.75, 2.95), 0.33, color=INK, fill=tint(ORANGE, 0.35), width=1.1, layer=FILL)
    words(c, 10.75, 2.95, "C")
    words(c, 11.75, 2.95, "CO$_2$", pos="right")
    way(c, (9.8, 2.75), (6.6, 1.95), color=INK, width=1.6)
    words(c, 6.6, 2.85, "taken up")
    green = "#3F7D3A"
    c.path([(5.2, 1.0), (5.25, 1.7), (5.2, 2.5)], smooth=True, color=green, width=2.4)
    for y, s, h in ((1.45, 1, 0.35), (1.7, -1, 0.4), (2.05, 1, 0.35), (2.2, -1, 0.35)):
        c.polygon([(5.22, y), (5.22 + 0.4 * s, y + h * 0.9), (5.22 + 0.95 * s, y + h), (5.22 + 0.6 * s, y + 0.1)], color=green, fill="#A9D3A0", width=1.0)
    words(c, 0.4, 1.5, "a plant", pos="right")
    words(c, 0.4, 0.5, "the ground", pos="right")


@figure("p10-10-bath-with-tap-and-drain", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three tubs with the same stream from the tap. In the first the water is low and a thin stream leaves, so the level climbs. In the second it is higher and more leaves. In the third the stream out is as thick as the stream in, and the level stays.")
def bath(c):
    """P10, Chapter 10, fig:mkn-bath. The width of a stream stands for its size, and the stream out is in proportion to the level."""
    page(c, FULL, 2.7)
    gain = 0.4
    for x, level, name in ((0.6, 0.3, "little runs out"), (4.95, 0.7, "more runs out"), (9.3, 1.0, "both streams are equal")):
        w, base, full = 3.3, 2.5, 1.9
        rect(c, x + 0.05, base, x + w - 0.05, base + full * level, color=tint(WATER, 0.6), fill=tint(WATER, 0.6), width=0.1, layer=BACK)
        rect(c, x + 0.75 - gain / 2, base + full * level, x + 0.75 + gain / 2, 5.6, color=tint(WATER, 0.35), fill=tint(WATER, 0.35), width=0.1, layer=BACK)
        out = gain * level
        rect(c, x + w - 0.8 - out / 2, 1.1, x + w - 0.8 + out / 2, base, color=tint(WATER, 0.35), fill=tint(WATER, 0.35), width=0.1, layer=BACK)
        c.path([(x, 4.9), (x, base), (x + w - 1.05, base)], color="#4B5563", width=2.0)
        c.path([(x + w - 0.55, base), (x + w, base), (x + w, 4.9)], color="#4B5563", width=2.0)
        c.path([(x + 0.1, 6.0), (x + 1.0, 6.0), (x + 1.0, 5.6), (x + 0.5, 5.6), (x + 0.5, 5.75), (x + 0.1, 5.75)], color="#4B5563", width=1.6)
        if level < 1:
            way(c, (x + 1.85, base + full * level + 0.1), (x + 1.85, base + full * level + 0.75), color=ORANGE, width=1.8)
            words(c, x + 2.0, base + full * level + 0.45, "climbs", pos="right", color=ORANGE)
        else:
            c.segment((x + 1.2, base + full + 0.03), (x + w - 0.05, base + full + 0.03), color=ORANGE, width=1.8)
            words(c, x + 2.2, base + full + 0.35, "stays", color=ORANGE)
        words(c, x + w / 2, 0.55, name)
    words(c, 1.8, 6.45, "the tap: always the same", pos="right")


@figure("p10-10-up-to-the-limit", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The stock as a part of the limit against time in half-lives. The curve reaches 50 percent after one half-life, 75 after two, 87.5 after three and 93.75 after four, and comes near the line at 100. A dashed straight line, for a stock of which nothing decays, passes 100 percent at 1.44 half-lives.")
def limit(c):
    """P10, Chapter 10, fig:mkn-limit."""
    page(c, FULL, 3.2)
    f = Plot(c, (1.4, 1.3, 13.1, 7.2), (0, 6), (0, 130))
    f.axes(xticks=range(7), yticks=(0, 25, 50, 75, 100, 125), xlabel="time, in half-lives", ylabel="stock, percent of the limit")
    f.level(100, color=GREY, width=1.2)
    end = 125 / (100 * math.log(2))
    f.points((0, end), (0, 125), color=GREY, width=1.6, dash="dashed")
    f.curve(lambda t: 100 * (1 - 0.5**t), 0, 6, color=MOTHER, width=2.4)
    t = np.arange(1, 5)
    f.dots(t, 100 * (1 - 0.5**t), r=2.6, color=MOTHER)
    for k, name, dy in ((1, "50", -8), (2, "75", -8), (3, "87.5", -8), (4, "93.75", -8)):
        f.text(k + 0.08, 100 * (1 - 0.5**k) + dy, name, color=MOTHER, pos="right")
    f.text(1.95, 119, "if nothing decayed", color=GREY, pos="right")
    f.text(5.9, 107, "the limit", color=GREY, pos="left")


@figure("p10-10-check-longer-or-not", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two stocks against time in hours, made at the same rate. P, with the half-life 2 hours, bends early and is nearly flat after 10 hours. S, with the half-life 20 hours, still climbs at 40 hours and is by then far higher than P.")
def longer(c):
    """P10, Chapter 10, fig:mkn-check-longer. Invented nuclides with the same rate of making: 100 nuclei per hour."""
    page(c, FULL, 3.1)
    f = Plot(c, (1.7, 1.3, 13.1, 6.95), (0, 40), (0, 2500))
    f.axes(xticks=range(0, 41, 10), yticks=(0, 500, 1000, 1500, 2000, 2500), xlabel="time, hours", ylabel="stock, nuclei")
    for half, color, name, at in ((2, ORANGE, "P, half-life 2 hours", (24, 430)), (20, MOTHER, "S, half-life 20 hours", (20.5, 1320))):
        top = 100 * half / math.log(2)
        f.curve(lambda t, h=half, top=top: top * (1 - 0.5 ** (t / h)), 0, 40, color=color, width=2.2)
        f.text(*at, name, color=color, pos="right")
    f.upright(10, 0, 2400, color=GREY)
