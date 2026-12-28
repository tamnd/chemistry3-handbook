"""P10, Chapter 12, sections 5 to 7 and the summary: eight atoms, a range, a stray click, four sentences, what was tested, a wrong idea, four pictures."""

from _p10_12 import (
    ALPHA,
    BACK,
    COLD,
    EVENTS,
    FLEROVIUM,
    FULL,
    GOLD,
    GREY,
    ICE,
    INK,
    PALE,
    RIGHT,
    WRONG,
    Plot,
    allowed,
    bold,
    card,
    cross,
    figure,
    lines,
    np,
    numbers,
    page,
    rect,
    sign,
    step,
    tick,
    tint,
    words,
)


@figure("p10-12-five-and-three", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The temperature of the wall against the number of the counter from 1 to 64. Eight filled stars. Five lie at 21 degrees Celsius at counters 2, 7, 9, 9 and 13. Three lie at counters 61, 62 and 62, between -121 and -136 degrees. The space between them is empty. Where two atoms share a counter, one is drawn a little beside the other.")
def ends(c):
    """fig:edg-five-and-three."""
    page(c, 2.9)
    f = Plot(c, (1.9, 1.1, 12.9, 6.5), (0, 65), (-170, 50))
    warm = [e for e in EVENTS if float(e["temperature_C"]) > 0]
    cold = [e for e in EVENTS if float(e["temperature_C"]) < -100]
    assert len(warm) == 5 and len(cold) == 3 and len(EVENTS) == 8
    a, b = f.at(0, 21)[1], f.at(0, -80)[1]
    rect(c, 1.9, a - 0.3, f.at(33.5, 0)[0], a + 0.75, tint(GOLD, 0.72), None, layer=BACK)
    rect(c, f.at(57, 0)[0], 1.1, 12.9, b, tint(ICE, 0.35), None, layer=BACK)
    f.axes(numbers((1, 16, 32, 48, 64)), numbers((0, -50, -100, -150)), "number of the counter", "temperature of the wall in °C", grid=False)
    seen = {}
    for e in EVENTS:
        k, t = int(e["counter"]), float(e["temperature_C"])
        n = seen[k] = seen.get(k, 0) + 1
        x, y = f.at(k, t)
        sign(c, "flerovium", x + (0 if t > 0 else 0.3 * (n - 1)), y + 0.32 * (n - 1) * (t > 0), 0.13)
    f.text(14.3, 21, "gold at 21 °C: five atoms", "right", dx=0.0, dy=0.2)
    f.text(56, -128, "ice: three atoms", "left", dx=0.0, dy=0.0, color=COLD)
    f.text(43, -45, "nothing", color=GREY)


@figure("p10-12-what-eight-allow", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Three horizontal bars on a scale from 0 to 100 percent, each with a dot at 62.5. For 5 of 8 the bar goes from 24 to 91, for 50 of 80 from 51 to 73, for 500 of 800 from 59 to 66.")
def allow(c):
    """fig:edg-what-eight-allow."""
    page(c, 2.2)
    f = Plot(c, (2.3, 1.1, 11.7, 5.1), (0, 100), (0, 4))
    f.axes([(v, f"{v}") for v in range(0, 101, 20)], [], "true share in percent", grid=False)
    want = {8: (24, 91), 80: (51, 73), 800: (59, 66)}
    for y, n, color in ((3.3, 8, FLEROVIUM), (2.0, 80, GREY), (0.7, 800, GREY)):
        k = n * 5 // 8
        lo, hi = (100 * v for v in allowed(k, n))
        assert (int(lo) if n == 8 else round(lo), int(hi) if n == 8 else round(hi)) == want[n], (lo, hi)
        a, b = f.at(lo, y), f.at(hi, y)
        rect(c, a[0], a[1] - 0.14, b[0], a[1] + 0.14, tint(color, 0.6), color, 1.0)
        f.dot(62.5, y, color, 0.12, full=n == 8)
        words(c, 2.05, a[1], f"{k} of {n}", "left", color=INK)
        words(c, a[0] - 0.15, a[1], f"{want[n][0]}", "left", color=color)
        words(c, b[0] + 0.15, a[1], f"{want[n][1]}" + (", as counted" if n == 8 else ", imagined"), "right", color=color)


@figure("p10-12-a-stray-click", size=(FULL, 2.8), aspect="auto", kind="story",
        alt="Three cards, each with a line of time and grey stray clicks. In the first one click has the right energy: many explanations. In the second a click follows soon at the same counter: few. In the third a further one follows: next to none.")
def stray(c):
    """fig:edg-stray."""
    page(c, 2.8)
    rng = np.random.default_rng(12)
    for i, (title, text) in enumerate((("one click", ("many explanations", "for it")), ("two that fit", ("few explanations", "besides an atom")), ("three that fit", ("next to nothing left", "for chance")))):
        x = 0.1 + 4.48 * i
        card(c, x, 0.1, x + 4.3, 6.95, GREY, 0.97)
        words(c, x + 2.15, 6.5, bold(title))
        for u, h in zip(np.linspace(0.35, 3.95, 13), rng.uniform(0.35, 2.3, 13), strict=True):
            if min(abs(u - v) for v in (1.0, 1.75, 2.9)) > 0.14:
                c.segment((x + u, 2.5), (x + u, 2.5 + h), color=PALE, width=2.0)
        c.segment((x + 0.2, 2.5), (x + 4.1, 2.5), color=INK, width=1.0)
        words(c, x + 4.1, 2.18, "time", "left", color=GREY, size="footnotesize")
        for j, (u, h, w) in enumerate(((1.0, 2.6, "1"), (1.75, 2.45, "2"), (2.9, 1.9, "3"))[:i + 1]):
            c.segment((x + u, 2.5), (x + u, 2.5 + h), color=(ALPHA, FLEROVIUM, COLD)[j], width=4.0)
            words(c, x + u, 2.75 + h, w, color=(ALPHA, FLEROVIUM, COLD)[j])
        lines(c, x + 2.15, 1.3, text)


@figure("p10-12-check-shown-or-hinted", size=(FULL, 2.3), aspect="auto", kind="story",
        alt="Four cards with a sentence each. A: part of the flerovium atoms stay on gold at 21 degrees Celsius. B: flerovium is a liquid. C: flerovium holds on to gold less than mercury does. D: 62.5 percent of all flerovium atoms stick to warm gold.")
def four(c):
    """fig:edg-check-shown."""
    page(c, 2.3)
    said = (("A", ("Part of the flerovium atoms", "stay on gold at 21 °C.")), ("B", ("Flerovium is a liquid.",)),
            ("C", ("Flerovium holds on to gold", "less than mercury does.")), ("D", (r"62.5\,\% of all flerovium", "atoms stick to warm gold.")))
    for i, (name, text) in enumerate(said):
        x, y = 0.1 + 6.72 * (i % 2), 2.95 - 2.8 * (i // 2)
        card(c, x, y, x + 6.54, y + 2.6, GREY, 0.97)
        words(c, x + 0.55, y + 1.3, bold(name))
        lines(c, x + 3.6, y + 1.3 + 0.22 * (len(text) - 1), text)


TESTED = {"Rf": 2, "Db": 2, "Sg": 2, "Bh": 1, "Hs": 1, "Mt": 0, "Ds": 0, "Rg": 0, "Cn": 1, "Nh": 1, "Fl": 1, "Mc": 1, "Lv": 0, "Ts": 0, "Og": 0}


@figure("p10-12-not-tested-yet", size=(FULL, 1.9), aspect="auto", kind="periodic-table",
        alt="Fifteen boxes from 104 to 118. Rutherfordium, dubnium and seaborgium are dark: some chemistry. Bohrium, hassium, copernicium, nihonium, flerovium and moscovium are light: a few atoms. Meitnerium, darmstadtium, roentgenium, livermorium, tennessine and oganesson are white: none.")
def tested(c):
    """fig:edg-not-tested."""
    page(c, 1.9)
    assert len(TESTED) == 15 and sum(v > 0 for v in TESTED.values()) == 9
    looks = {2: (FLEROVIUM, "white"), 1: (tint(FLEROVIUM, 0.72), INK), 0: ("white", GREY)}
    s = 0.88
    for i, (name, v) in enumerate(TESTED.items()):
        x = 0.13 + i * s
        rect(c, x, 2.35, x + s - 0.07, 3.95, looks[v][0], GREY, 0.9)
        words(c, x + s / 2 - 0.035, 3.55, str(104 + i), color=looks[v][1], size="footnotesize")
        words(c, x + s / 2 - 0.035, 2.85, bold(name) if v else name, color=looks[v][1])
    for x, v, text in ((0.6, 2, "some chemistry"), (4.9, 1, "a few atoms"), (8.6, 0, "none")):
        rect(c, x, 0.95, x + 0.45, 1.4, looks[v][0], GREY, 0.9)
        words(c, x + 0.65, 1.17, text, "right")
    words(c, 13.2, 4.45, "7th row, 104 to 118", "left", color=GREY)


def touches(c, x0, y, n, wide, high=0.9):
    """An atom that hops along a wall at the height y."""
    for j in range(n):
        a, b = x0 + j * wide, x0 + (j + 1) * wide
        us = np.linspace(0, 1, 15)
        c.path([(a + (b - a) * u, y + 0.18 + high * 4 * u * (1 - u)) for u in us], color=GREY, width=1.1, dash="dashed")


@figure("p10-12-error-no-piece-no-element", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Left: an empty flask with a label, and a red cross at the words: no piece, so no chemistry. Right: one atom hops along a wall of gold and stays at one place, and a green tick at the words: one atom, touched and left many thousand times, shows how strongly it holds.")
def error(c):
    """fig:edg-error-no-piece."""
    page(c, 2.5)
    card(c, 0.1, 0.1, 6.55, 6.2, WRONG, 0.97)
    card(c, 6.8, 0.1, 13.25, 6.2, RIGHT, 0.97)
    x, y = 3.3, 2.3
    c.path([(x - 0.35, y + 3.2), (x - 0.35, y + 2.2), (x - 1.5, y + 0.25), (x - 1.35, y), (x + 1.35, y), (x + 1.5, y + 0.25), (x + 0.35, y + 2.2), (x + 0.35, y + 3.2)], color=INK, width=1.6)
    c.segment((x - 0.5, y + 3.2), (x + 0.5, y + 3.2), color=INK, width=1.6)
    rect(c, x - 0.6, y + 0.45, x + 0.6, y + 1.05, "white", GREY, 0.9)
    words(c, x, y + 0.75, "Fl")
    cross(c, 0.65, 1.3)
    lines(c, 3.5, 1.5, ("no piece in the flask,", "so there is no chemistry"))
    rect(c, 7.1, 2.3, 12.95, 2.65, tint(GOLD, 0.2), GREY, 0.7)
    touches(c, 7.4, 2.65, 5, 0.85)
    sign(c, "flerovium", 11.65, 2.87, 0.19)
    step(c, (11.65, 3.2), (11.65, 4.1), color=ALPHA)
    words(c, 11.65, 4.4, "click", color=ALPHA)
    words(c, 9.0, 4.4, "many thousand touches", color=GREY)
    tick(c, 7.3, 1.3)
    lines(c, 10.3, 1.5, ("the place where one atom", "stays says how strongly it holds"))


@figure("p10-12-summary-chance-place-energy", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="Four cards. One atom in place of a piece. A wall that it touches again and again. The place where it stops, on a scale from warm to cold, gives the hold. Five of eight atoms, with a range from 24 to 91 percent.")
def summary(c):
    """fig:edg-summary."""
    page(c, 2.4)
    w = 3.2
    xs = [0.1 + 3.35 * i for i in range(4)]
    for x, text in zip(xs, (("one atom,", "one chance"), ("a wall, touched", "again and again"), ("the place", "gives the hold"), ("a count", "with its range")), strict=True):
        card(c, x, 0.1, x + w, 5.95, GREY, 0.97)
        lines(c, x + w / 2, 1.25, text)
    y = 3.6
    sign(c, "flerovium", xs[0] + w / 2, y, 0.34)
    x = xs[1]
    rect(c, x + 0.2, y - 0.9, x + w - 0.2, y - 0.6, tint(GOLD, 0.2), GREY, 0.7)
    touches(c, x + 0.35, y - 0.6, 3, 0.7, 1.3)
    sign(c, "flerovium", x + 2.62, y - 0.36, 0.19)
    x = xs[2]
    for a, b, color in ((0.2, 1.5, tint(GOLD, 0.15)), (1.5, 2.4, tint(GOLD, 0.7)), (2.4, 3.0, ICE)):
        rect(c, x + a, y - 0.9, x + b, y - 0.6, color, GREY, 0.7)
    for u, name in ((0.45, "mercury"), (0.95, "flerovium"), (2.55, "flerovium"), (2.85, "radon")):
        sign(c, name, x + u, y - 0.32, 0.14)
    words(c, x + 0.2, y + 0.45, "strong", "right", color=GREY)
    words(c, x + w - 0.2, y + 0.45, "weak", "left", color=GREY)
    step(c, (x + 1.45, y + 0.45), (x + 2.05, y + 0.45), color=GREY)
    x = xs[3]
    for j in range(8):
        sign(c, "flerovium", x + 0.43 + 0.33 * j, y + 0.6, 0.13, full=j < 5)
    lo, hi = allowed(5, 8)
    u = x + 0.3
    c.segment((u, y - 0.5), (u + 2.6, y - 0.5), color=INK, width=0.9)
    rect(c, u + 2.6 * lo, y - 0.62, u + 2.6 * hi, y - 0.38, tint(FLEROVIUM, 0.6), FLEROVIUM, 0.9)
    words(c, u, y - 0.95, "0", size="footnotesize")
    words(c, u + 2.6, y - 0.95, "1", size="footnotesize")
