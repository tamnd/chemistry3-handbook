"""P10, Chapter 12, section 3: the speed of the first electron, the clouds that move, four metals, the outer levels of lead and flerovium, a trend that breaks."""

from _p10_12 import COLD, FILL, FLEROVIUM, FULL, GOLD, GREY, INK, MARK, WRONG, Plot, bold, card, figure, lines, math, np, numbers, page, soft, step, tint, words


def factor(z):
    return 1 / math.sqrt(1 - (z / 137) ** 2)


@figure("p10-12-speed-against-z", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Two graphs over the number of protons from 0 to 137. Above, the speed as a share of the speed of light: a straight line, with copper at 0.21, gold at 0.58, lead at 0.60 and flerovium at 0.83. "
            "Below, the factor: it stays near 1 for a long time and bends up, 1.02 for copper, 1.22 for gold, 1.25 for lead and 1.80 for flerovium, and has no end at 137.")
def speed(c):
    """fig:edg-speed. The moving form is interactive/speed-against-z."""
    page(c, 3.4)
    up = Plot(c, (1.3, 5.25, 12.9, 7.8), (0, 137), (0, 1))
    up.axes([], numbers((0, 0.5, 1)), ylabel="speed of the first electron, as a share of the speed of light (model)")
    low = Plot(c, (1.3, 1.1, 12.9, 4.35), (0, 137), (1, 3))
    low.axes(numbers((0, 20, 40, 60, 80, 100, 120, 137)), numbers((1, 2, 3)), "number of protons", "factor (model)")
    up.curve([0, 137], [0, 1], GREY)
    z = np.linspace(0, 129.1, 300)
    low.curve(z, [factor(v) for v in z], GREY)
    for n, name, color, left in ((29, "copper", "#B45309", True), (79, "gold", "#A16207", True), (82, "lead", INK, False), (114, "flerovium", FLEROVIUM, True)):
        up.dot(n, n / 137, color, full=False)
        low.dot(n, factor(n), color, full=False)
        up.text(n, n / 137, f"{name} {n / 137:.2f}", "left" if left else "right", dx=-0.18 if left else 0.18, dy=0.14 if left else -0.16, color=color)
        low.text(n, factor(n), f"{name} {factor(n):.2f}", "left" if left else "right", dx=-0.1 if left else 0.2, dy=0.3 if left else -0.18, color=color)
    c.segment(low.at(137, 1), low.at(137, 3), color=WRONG, width=1.0, dash="dashed")
    low.text(129, 2.75, "no end", "left", dx=-0.2, color=WRONG)
    assert [round(factor(v), 2) for v in (29, 79, 82, 114)] == [1.02, 1.22, 1.25, 1.8]


def cloud(c, x, y, r, color, dash="solid", k=0.7):
    c.circle((x, y), r, fill=tint(color, k), color=color, width=1.4, dash=dash, layer=FILL)


def lobes(c, x, y, r, color, arms=2, turn=0.0, k=0.7):
    """A p cloud (2 arms) or a d cloud (4 arms) as petals around the nucleus."""
    for j in range(arms):
        a = turn + math.tau * j / arms
        pts = []
        for t in np.linspace(-1, 1, 40):
            q = r * math.cos(t * math.pi / 2) ** 0.8
            b = a + t * (0.62 if arms == 2 else 0.42)
            pts.append((x + q * math.cos(b), y + q * math.sin(b)))
        c.path(pts, closed=True, color=color, width=1.3, fill=tint(color, k), layer=FILL)


def core(c, x, y):
    c.circle((x, y), 0.07, fill=INK, color=INK, width=0.5, layer=MARK)


@figure("p10-12-s-closer-d-looser", size=(FULL, 2.8), aspect="auto", kind="orbital",
        alt="Three panels. The s cloud: a dashed large circle and inside it a smaller filled one. The p shell: one round filled cloud drawn in, and two clouds with lobes that stay outside. The d cloud: four petals, the filled ones larger than the dashed ones.")
def move(c):
    """fig:edg-s-closer."""
    page(c, 2.8)
    for k, (name, text) in enumerate((("s", ["the s cloud", "draws in"]), ("p", ["the p shell splits:", "one draws in, two stay"]), ("d", ["the d cloud", "gets looser"]))):
        x = 0.1 + 4.5 * k
        card(c, x, 0.7, x + 4.3, 7.0, GREY, 0.97)
        words(c, x + 2.15, 6.55, bold(name))
        lines(c, x + 2.15, 1.55, text)
    y = 4.2
    # s
    c.circle((2.25, y), 1.75, color=GREY, width=1.1, dash="dashed")
    cloud(c, 2.25, y, 1.2, FLEROVIUM)
    core(c, 2.25, y)
    for a in (45, 135, 225, 315):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        step(c, (2.25 + 1.72 * u, y + 1.72 * v), (2.25 + 1.24 * u, y + 1.24 * v), color=WRONG, width=1.3)
    # p
    lobes(c, 6.75, y + 1.15, 1.2, COLD)
    core(c, 6.75, y + 1.15)
    lobes(c, 6.0, y - 0.95, 0.75, COLD, turn=math.pi / 2)
    lobes(c, 6.0, y - 0.95, 0.75, COLD, turn=0)
    core(c, 6.0, y - 0.95)
    cloud(c, 7.75, y - 0.95, 0.55, FLEROVIUM)
    core(c, 7.75, y - 0.95)
    words(c, 6.75, y + 1.85, "light atom: three alike", size="footnotesize")
    words(c, 6.75, y + 0.15, "heavy atom: two and one", size="footnotesize")
    # d
    for s, color in ((1.75, COLD), (1.35, None)):
        for j in range(4):
            a = math.pi / 4 + math.tau * j / 4
            pts = []
            for t in np.linspace(-1, 1, 40):
                q = s * math.cos(t * math.pi / 2) ** 0.8
                b = a + 0.42 * t
                pts.append((11.25 + q * math.cos(b), y + q * math.sin(b)))
            if color:
                c.path(pts, closed=True, color=color, width=1.4, fill=tint(color, 0.7), layer=FILL)
            else:
                c.path(pts, closed=True, color=GREY, width=1.1, dash="dashed")
    core(c, 11.25, y)
    words(c, 6.73, 0.3, "dashed: without the effect of speed", color=GREY, size="footnotesize")


@figure("p10-12-gold-is-yellow", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Four panels. Silver: the inner effect is small, a white metal. Gold: the d level rises and the s level falls, a yellow metal. Mercury: the s pair is drawn in, a liquid metal. Copernicium: the s pair is drawn in far more, computed: a liquid near room temperature that boils at 67 degrees Celsius.")
def metals(c):
    """fig:edg-gold-yellow."""
    page(c, 2.6)
    four = (("silver", "47", "#D8DCE2", ["inner effect:", "small"], ["white"]), ("gold", "79", GOLD, ["s lower,", "d higher"], ["yellow"]),
            ("mercury", "80", "#C3CAD3", ["the s pair", "drawn in"], ["liquid"]), ("copernicium", "112", "#E2E8F0", ["the s pair", "far more so"], ["computed: a liquid,", "boils at 67 °C"]))
    for k, (name, z, color, why, look) in enumerate(four):
        x = 0.1 + 3.36 * k
        card(c, x, 0.15, x + 3.18, 6.45, GREY, 0.97)
        words(c, x + 1.59, 6.0, bold(f"{z} {name}"))
        lines(c, x + 1.59, 5.2, why, color=COLD)
        m, y = x + 1.59, 2.9
        if k < 2:                                          # a bar of metal
            c.polygon([(m - 1.0, y - 0.35), (m + 0.6, y - 0.35), (m + 0.45, y + 0.3), (m - 0.85, y + 0.3)], fill=color, color=INK, width=1.0, layer=FILL)
            c.polygon([(m + 0.6, y - 0.35), (m + 1.0, y + 0.0), (m + 0.85, y + 0.55), (m + 0.45, y + 0.3)], fill=tint(INK, 0.55) if k == 0 else "#C99718", color=INK, width=1.0, layer=FILL)
            c.polygon([(m - 0.85, y + 0.3), (m + 0.45, y + 0.3), (m + 0.85, y + 0.55), (m - 0.45, y + 0.55)], fill="white" if k == 0 else "#F6DA85", color=INK, width=1.0, layer=FILL)
        else:                                              # drops
            for dx, r in ((-0.55, 0.42), (0.4, 0.58)):
                pts = soft([(m + dx - r, y - 0.35), (m + dx + r, y - 0.35), (m + dx + 1.05 * r, y + 0.45 * r), (m + dx, y - 0.35 + 1.5 * r), (m + dx - 1.05 * r, y + 0.45 * r)])
                c.path(pts, closed=True, color=INK if k == 2 else FLEROVIUM, width=1.1, fill=color if k == 2 else "white", dash="solid" if k == 2 else "dashed", layer=FILL)
        if len(look) == 1:
            words(c, m, 1.45, look[0])
        else:
            lines(c, m, 1.65, look, color=FLEROVIUM)


@figure("p10-12-closed-shell-at-114", size=(FULL, 3.1), aspect="auto", kind="orbital",
        alt="Levels of lead on the left and of flerovium on the right. In both a low s level with two electrons and a p shell that is split into a lower level with two electrons and an upper empty level with four places. The gap in the p shell is narrow in lead and wide in flerovium.")
def shell(c):
    """fig:edg-closed-shell."""
    page(c, 3.1)
    step(c, (0.45, 0.8), (0.45, 7.0), width=1.1, color=GREY)
    words(c, 0.45, 7.4, "energy", color=GREY)
    for x, name, s, low, high in ((3.9, "82 lead", 1.7, 4.0, 5.0), (9.9, "114 flerovium", 1.1, 3.1, 5.9)):
        words(c, x, 7.4, bold(name))
        for y, places, full in ((s, 1, 1), (low, 1, 1), (high, 2, 0)):
            for j in range(places):
                u = x + (j - (places - 1) / 2) * 1.35
                c.segment((u - 0.55, y), (u + 0.55, y), color=INK, width=2.0)
                if full:
                    for d in (-0.17, 0.17):
                        c.circle((u + d, y + 0.17), 0.11, fill=FLEROVIUM, color=None, layer=MARK)
        words(c, x - 0.8, s, "s", "left")
        words(c, x - 0.8, low, "p, one room", "left")
        words(c, x + 1.5, high, "p, two rooms", "right")
        c.path([(x + 0.85, low), (x + 0.85, high - 0.12)], color=WRONG, width=1.5, arrow="->")
        lines(c, x + 1.05, (low + high) / 2 + (0.0 if high - low < 2 else 0.2), ["bonds pay"] if high - low < 2 else ["more than", "3 eV"], pos="right", color=WRONG)
    words(c, 6.9, 0.25, "a sketch, the heights are not to scale", color=GREY)


@figure("p10-12-check-trend-that-breaks", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Boiling points in degrees Celsius against the row of the table. Filled dots: neon -246, argon -186, krypton -153, xenon -108. A dashed line through the last three goes on to about -32 in row 7. An open square in row 7 stands far above it at 177. Row 6, radon, has no point.")
def trend(c):
    """fig:edg-check-trend."""
    page(c, 3.1)
    gases = ((2, "neon", -246.1), (3, "argon", -185.9), (4, "krypton", -153.2), (5, "xenon", -108.1))
    f = Plot(c, (1.6, 1.1, 12.9, 7.1), (1.5, 7.5), (-275, 225))
    f.axes(numbers(range(2, 8)), numbers((-200, -100, 0, 100, 200)), "row of the table", "boiling point in °C")
    for n, name, t in gases:
        f.dot(n, t, INK, 0.1)
        f.text(n, t, name, "right", dx=0.2, dy=0.05 if n == 2 else -0.25)
    a, b = np.polyfit([3, 4, 5], [t for n, _, t in gases if n > 2], 1)
    f.curve([3, 7], [a * 3 + b, a * 7 + b], GREY, 1.3, "dashed")
    assert round(a * 7 + b) == -32
    f.dot(7, a * 7 + b, GREY, 0.1, full=False)
    f.text(7, a * 7 + b, "the ruler: $-$32", "left", dx=-0.1, dy=0.4, color=GREY)
    u, v = f.at(7, 177)
    c.polygon([(u - 0.11, v - 0.11), (u + 0.11, v - 0.11), (u + 0.11, v + 0.11), (u - 0.11, v + 0.11)], fill="white", color=WRONG, width=1.3, layer=MARK)
    words(c, u - 0.3, v, "computed for oganesson: 177", "left", color=WRONG)
    f.text(6, -230, "radon is left out", color=GREY)
