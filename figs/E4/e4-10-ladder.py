"""E4, Chapter 10: oxygen as a price. The four buffers come from data/E4/mineral-energies, the places of the mantle and of the lavas from
Aulbach 2019 and Hu 2024."""

from _e4_rbd import (
    BACK,
    BAD,
    BLACK,
    FILL,
    FULL,
    GREEN,
    GREY,
    HEM,
    INK,
    KELVIN,
    MAG,
    MARK,
    MELT,
    METAL,
    OXYGEN,
    PAIRS,
    PALE,
    RED,
    RGAS,
    W,
    Plot,
    ball,
    bold,
    card,
    figure,
    lines,
    math,
    np,
    page,
    price,
    rect,
    ring,
    signed,
    stone,
    ten,
    tint,
    way,
    words,
)


@figure("e4-10-a-pressure-nobody-pumps", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Left: a pump on a pot with orange melt; its dial stands at zero, for there is no gas to pump. Right: a scale of prices. Four bars show what one mole of oxygen costs at 1000 °C: 137 kJ from hematite with magnetite, 253 from nickel oxide with nickel, 269 from quartz, fayalite and magnetite, and 362 from wüstite with iron. The lower the fugacity, the longer the bar.")
def pump(c):
    """E4, Chapter 10, fig:rbd-pump."""
    page(c, FULL, 3.0)
    rect(c, 0.5, 0.9, 4.3, 2.5, color=None, fill=tint(MELT, 0.35))
    c.path([(0.5, 3.3), (0.5, 0.9), (4.3, 0.9), (4.3, 3.3)], width=2.0)
    c.segment((0.5, 2.5), (4.3, 2.5), color=MELT, width=1.4)
    words(c, 2.4, 1.7, "melt, 1000 °C")
    rect(c, 0.4, 3.3, 4.4, 3.55, fill=tint(METAL, 0.6))
    c.path([(2.4, 3.55), (2.4, 4.6)], width=3.0, color=METAL)
    rect(c, 1.75, 4.6, 3.05, 6.3, fill=tint(METAL, 0.85))                # the pump
    rect(c, 1.8, 5.45, 3.0, 5.62, fill=METAL)
    c.segment((2.4, 5.62), (2.4, 6.85), width=2.0)
    c.segment((2.0, 6.85), (2.8, 6.85), width=2.6)
    c.circle((3.75, 5.35), 0.5, fill="white", width=1.2, layer=FILL)      # the dial
    c.segment((3.05, 5.35), (3.25, 5.35), width=1.6)
    c.segment((3.75, 5.35), (3.42, 5.1), color=BAD, width=1.6, layer=MARK)
    words(c, 3.8, 4.55, "no gas", pos="right")
    words(c, 2.4, 0.4, "a gas that is not there")
    c.segment((5.55, 0.5), (5.55, 6.9), color=PALE, width=0.8)
    bold(c, 5.9, 6.75, "what one mole of O$_2$ costs at 1000 °C", pos="right")
    names = {"HM": ("hematite", "magnetite"), "NNO": ("nickel oxide", "nickel"), "QFM": ("quartz, fayalite", "magnetite"), "IW": ("wüstite", "iron")}
    want = {"HM": 137, "NNO": 253, "QFM": 269, "IW": 362}
    for k, p in enumerate(PAIRS):
        lf = price(p, 1000)
        kj = -lf * math.log(10) * RGAS * (1000 + KELVIN) / 1000
        assert abs(kj - want[p]) <= 0.6, (p, kj)
        y = 5.55 - 1.35 * k
        lines(c, 8.35, y + 0.21, names[p], step=0.44, pos="left")
        rect(c, 8.55, y - 0.3, 8.55 + kj / 125, y + 0.3, color=PAIRS[p][1], fill=tint(PAIRS[p][1], 0.65))
        words(c, 8.65, y, f"{want[p]} kJ", pos="right")
        words(c, W - 0.05, y, ten(f"{lf:.1f}") + " bar", pos="left")


def store(c, x, y, full, free, color, name, wide=2.6):
    """A shelf with places for oxygen: full ones and free ones."""
    card(c, x, y, x + wide, y + 2.2, color=color, fill=tint(color, 0.86), width=1.4)
    n = full + free
    for k in range(n):
        u, v = x + wide * (k % 3 + 0.5) / 3, y + 1.55 - 0.72 * (k // 3)
        if k < full:
            ball(c, u, v, 0.26, OXYGEN, k=0.35)
        else:
            c.circle((u, v), 0.26, color=GREY, fill="white", width=1.0, dash="dashed", layer=FILL)
    bold(c, x + wide / 2, y - 0.35, name)


@figure("e4-10-two-minerals-hold-the-price", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Above, two shelves: magnetite has four full places for oxygen and two free ones, hematite has six full places. Arrows between them show oxygen that comes in and goes out. Below, a line of the price against the oxygen that is added: low while there is only magnetite, flat while both minerals are there, and rising when only hematite is left.")
def two_minerals(c):
    """E4, Chapter 10, fig:rbd-two-minerals."""
    page(c, FULL, 3.1)
    store(c, 0.6, 4.6, 4, 2, BLACK, "magnetite")
    store(c, 5.4, 4.6, 6, 0, RED, "hematite")
    way(c, (3.4, 6.1), (5.2, 6.1), color=OXYGEN)
    words(c, 4.3, 6.45, "O$_2$ in")
    way(c, (5.2, 5.3), (3.4, 5.3), color=OXYGEN)
    words(c, 4.3, 4.95, "O$_2$ out")
    lines(c, 8.75, 6.35, ["Both are there:", "the store takes and gives,", "and the price stays."], step=0.55)
    p = Plot(c, (1.0, 0.75, 13.0, 3.25), (0, 10), (0, 3))
    p.axes(ylabel="log of the oxygen fugacity")
    words(c, 13.0, 0.4, "oxygen that has come in", pos="left")
    x = np.linspace(0, 1.2, 20)
    p.points(1.6 * x / 1.2 + 0.3, 0.25 + 1.0 * (x / 1.2) ** 2, color=BLACK, width=2.0)
    p.line((1.9, 1.25), (7.6, 1.25), color=INK, width=3.0)
    p.points(7.6 + 1.6 * x / 1.2, 1.25 + 1.45 * (x / 1.2) ** 0.6, color=RED, width=2.0)
    p.line((1.9, 0), (1.9, 1.25), color=GREY, width=0.8, dash="dashed")
    p.line((7.6, 0), (7.6, 1.25), color=GREY, width=0.8, dash="dashed")
    p.text(4.75, 1.7, "both: the price is held")
    p.text(4.75, 0.75, "drawn, not computed", color=GREY)
    lines(c, *p.at(0.15, 2.2), ["only", "magnetite"], color=BLACK, step=0.42)
    lines(c, *p.at(9.95, 0.95), ["only", "hematite"], color=RED, pos="left", step=0.42)


def buffers(c, height, xs=(700, 1200), ys=(-22, 0), names=True, xt=(700, 800, 900, 1000, 1100, 1200), right=9.4):
    """The four lines of the buffers."""
    page(c, FULL, height)
    p = Plot(c, (1.2, 1.15, right, 2.54 * height - 0.75), xs, ys)
    for y in range(-20, 1, 5):
        if y > ys[0]:
            p.line((xs[0], y), (xs[1], y), color=PALE, width=0.6)
    p.axes(xt, [y for y in range(-20, 1, 5) if y >= ys[0]], "temperature, °C", "log of the oxygen fugacity in bar", fx="{:.0f}")
    x = np.linspace(*xs, 101)
    for k, (n, (_, color)) in enumerate(PAIRS.items()):
        p.points(x, [price(n, t) for t in x], color=color, width=2.0, dash=("solid", "dashed", "solid", "dashed")[k])
    if names:
        for n, up in (("HM", 0), ("NNO", 0.45), ("QFM", -0.45), ("IW", 0)):
            p.text(xs[1] + (xs[1] - xs[0]) * 0.02, price(n, xs[1]) + up, PAIRS[n][0], color=PAIRS[n][1], pos="right")
    return p


@figure("e4-10-ladder-of-buffers", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="The logarithm of the oxygen fugacity against the temperature from 700 to 1200 °C for four buffers. All four lines rise side by side. Highest: hematite with magnetite, from -12.1 to -2.8. Then nickel oxide with nickel, from -16.3 to -7.8, and a little below it quartz, fayalite and magnetite, from -17.0 to -8.3. Lowest: wüstite with iron, from -21.5 to -11.9.")
def ladder(c):
    """E4, Chapter 10, fig:rbd-ladder."""
    p = buffers(c, 3.4)
    assert [round(price(n, 700), 1) for n in PAIRS] == [-12.1, -16.3, -17.0, -21.5]
    p.text(715, -1.6, "loosely held", pos="right", color=GREY)
    p.text(1190, -20.6, "firmly held", pos="left", color=GREY)


@figure("e4-10-problem-two-basalts", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="The four lines of the buffers from 1000 to 1220 °C, and two invented glass drops as open rings: A at 1200 °C and -8.0, B at 1050 °C and -10.0. Both lie a little above the line of quartz, fayalite and magnetite.")
def two_basalts(c):
    """E4, Chapter 10, fig:rbd-two-basalts."""
    p = buffers(c, 3.3, xs=(1000, 1220), ys=(-17, 0), xt=(1000, 1050, 1100, 1150, 1200))
    assert [round(price(n, 1050), 2) for n in PAIRS] == [-4.83, -9.64, -10.30, -14.04]
    for x, y, name, dx, dy in ((1200, -8.0, "A", 0, 1.0), (1050, -10.0, "B", 0, 1.1)):
        ring(c, p.at(x, y), INK, r=0.1)
        p.text(x + dx, y + dy, rf"\textbf{{{name}}}")
    p.text(1006, -16.1, "rings: invented", pos="right", color=GREY)


@figure("e4-10-distance-from-the-pair", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A level scale from -6 to 8, in powers of ten from the buffer of quartz, fayalite and magnetite, which stands at 0. The upper mantle when the core formed lies at -4.5, the mantle of today near 0, and lavas above sinking plates between 1 and 2. Below the scale stand two pairs at 1200 °C: wüstite with iron at -3.6 and hematite with magnetite at 5.5.")
def distance(c):
    """E4, Chapter 10, fig:rbd-distance."""
    page(c, FULL, 2.4)
    p = Plot(c, (0.5, 2.6, 13.0, 5.6), (-6, 8), (0, 3))
    q = {n: price(n, 1200) - price("QFM", 1200) for n in PAIRS}
    assert round(q["IW"], 2) == -3.59 and round(q["HM"], 2) == 5.52
    c.segment(p.at(-6, 0), p.at(8, 0), width=1.2)
    for v in range(-6, 9, 2):
        c.segment(p.at(v, 0), p.at(v, 0.1), width=0.8)
        words(c, *p.at(v, -0.22), signed(v), size="footnotesize", tick=True)
    p.line((0, 0), (0, 2.1), color=BLACK, width=2.0)
    p.text(0, 2.75, r"\textbf{quartz, fayalite, magnetite}", color=BLACK)
    c.point(p.at(-4.5, 0.55), color=INK, r=2.8)
    lines(c, *p.at(-4.5, 1.85), ["mantle when", "the core formed"], pos="center")
    c.polygon([p.at(-0.7, 0.35), p.at(0.7, 0.35), p.at(0.7, 0.8), p.at(-0.7, 0.8)], fill=tint(GREEN, 0.5), color=None, layer=BACK)
    p.text(-0.9, 1.2, "mantle today", pos="left", color=GREEN)
    c.polygon([p.at(1, 0.35), p.at(2, 0.35), p.at(2, 0.8), p.at(1, 0.8)], fill=tint(MELT, 0.35), color=MELT, width=1.0, layer=FILL)
    lines(c, *p.at(1.0, 1.75), ["lavas above", "sinking plates"], color=MELT)
    for n, text in (("IW", ("wüstite, iron",)), ("HM", ("hematite, magnetite",))):
        x = p.at(q[n], 0)[0]
        c.segment((x, 1.75), (x, 1.15), color=PAIRS[n][1], width=2.0)
        words(c, x, 0.8, text[0], color=PAIRS[n][1])
    words(c, p.at(1, 0)[0], 1.45, "at 1200 °C:", color=GREY)
    words(c, 6.75, 0.25, "powers of ten below or above the pair", color=GREY)


@figure("e4-10-check-which-pair", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Five closed capsules with their minerals. 1: hematite and magnetite. 2: quartz, fayalite and magnetite. 3: hematite and iron. 4: nickel and hematite. 5: nickel oxide and iron.")
def which_pair(c):
    """E4, Chapter 10, fig:rbd-check-which-pair."""
    page(c, FULL, 2.5)
    red, black, metal, nickel, quartz, green = RED, BLACK, METAL, "#94A3B8", "#E5E7EB", GREEN
    sets = ((("hematite", red), ("magnetite", black)), (("quartz", quartz), ("fayalite", green), ("magnetite", black)), (("hematite", red), ("iron", metal)),
            (("nickel", nickel), ("hematite", red)), (("nickel oxide", "#6EAF6E"), ("iron", metal)))
    for k, group in enumerate(sets):
        x = 0.15 + 2.67 * k
        card(c, x, 2.35, x + 2.45, 5.25, color=INK, fill="white", width=1.2, r=0.5)
        bold(c, x + 1.22, 5.7, str(k + 1))
        n = len(group)
        for j, (name, color) in enumerate(group):
            place = ((0.75, 4.3), (1.7, 3.35)) if n == 2 else ((0.72, 4.45), (1.75, 3.95), (0.95, 3.1))
            u, v = place[j]
            stone(c, x + u, v, 0.55 if n == 2 else 0.47, color, seed=10 * k + j + 2, k=0.2, edge=INK)
            words(c, x + 1.22, 1.85 - 0.5 * j, name)
    words(c, W / 2, 0.2, "each closed and kept at 1000 °C", color=GREY)
