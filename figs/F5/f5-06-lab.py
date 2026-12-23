"""F5, Chapter 6, Sections 6 and 7: the drop on film, and three floors on a real record."""

from _f5_06 import (BACK, CHOSEN, FILL, FINE, FULL, INK, LOST, RAW, ROOT2PI, STRUT, Plot, bell, figure, letter, line, np, page, record, strips, tint)

WATER, DYE, WOOD, BOOK = "#BFD9E8", "#2456C7", "#D9C29A", "#B9C4B0"


def box(c, x0, y0, x1, y1, fill, color=INK, width=0.9, layer=FILL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, layer=layer)


@figure("f5-06-lab-drop-from-above", size=(FULL, 2.65), kind="apparatus",
        alt="Left, from the front: on a table stand two equally high piles of wide books, with room between them. A board lies flat across both. A phone lies on the middle of the board, and its camera looks down past the edge into a white dish "
            "with water on a tray between the piles. Right, from above: the board on its two piles, the phone on it with only one end past the edge, and the dish with the drop under this end.")
def lab_drop(c):
    page(c, FULL, 2.65)
    letter(c, 0.35, 6.4, "A")
    c.text((0.75, 6.4), STRUT + "from the front", pos="right", gap=0)
    box(c, 0.1, 0.85, 7.0, 1.1, WOOD)                                            # table
    for u in (0.55, 5.05):
        for k in range(4):
            box(c, u, 1.1 + 0.6 * k, u + 1.5, 1.7 + 0.6 * k, BOOK, width=0.7)
            c.segment((u + 0.14, 1.18 + 0.6 * k), (u + 0.14, 1.62 + 0.6 * k), color="muted", width=0.6)
    box(c, 0.3, 3.5, 6.8, 3.72, WOOD)                                            # board
    box(c, 3.2, 3.72, 3.9, 3.9, "#4A4F58")                                       # the end of the phone
    c.circle((3.55, 3.66), 0.09, color=INK, width=0.6, fill=INK)                 # camera
    box(c, 2.25, 1.1, 4.85, 1.2, "#EAEAEA", width=0.7)                           # tray
    box(c, 2.6, 1.23, 4.5, 1.52, WATER, color=None)
    c.path([(2.5, 1.72), (2.6, 1.23), (4.5, 1.23), (4.6, 1.72)], color=INK, width=1.3)
    c.circle((3.55, 1.48), 0.1, color=None, fill=DYE)
    for u in (2.62, 4.48):
        c.segment((3.55, 3.57), (u, 1.6), color=CHOSEN, width=0.7, dash="dashed")
    c.text((3.55, 4.95), STRUT + "phone, its camera past the edge", size=FINE)
    c.segment((3.55, 4.75), (3.55, 3.92), color="muted", width=0.7)
    c.text((0.95, 4.2), STRUT + "board", size=FINE)
    c.text((1.35, 2.6), STRUT + "books", size=FINE)
    c.text((5.85, 2.6), STRUT + "books", size=FINE)
    c.text((3.55, 0.45), STRUT + "white dish on a tray, piles up to 20 cm high", size=FINE)

    letter(c, 7.6, 6.4, "B")
    c.text((8.0, 6.4), STRUT + "from above", pos="right", gap=0)
    box(c, 7.45, 0.85, 13.3, 6.0, tint(WOOD, 0.6), width=0.8, layer=BACK)
    box(c, 8.0, 2.25, 10.6, 4.65, "#EAEAEA", width=0.7)                         # tray and dish, partly under the board
    c.circle((9.2, 3.45), 1.05, color=INK, width=1.3, fill=tint(WATER, 0.35), layer=FILL)
    c.circle((9.2, 3.45), 0.3, color=None, fill=tint(DYE, 0.35), layer=FILL)
    c.circle((9.2, 3.45), 0.17, color=None, fill=DYE, layer=FILL)
    box(c, 10.0, 0.95, 12.3, 2.1, BOOK, width=0.7)
    box(c, 10.0, 4.8, 12.3, 5.9, BOOK, width=0.7)
    box(c, 9.75, 1.5, 12.6, 5.35, WOOD)
    c.rounded_rect(9.15, 3.0, 11.3, 3.9, 0.12, color=INK, width=0.9, fill="#4A4F58", layer=FILL)
    c.circle((9.38, 3.45), 0.1, color="white", width=0.8, fill=INK)
    c.text((11.15, 4.6), STRUT + "board", size=FINE)
    c.text((11.95, 3.45), STRUT + "phone", size=FINE)
    c.text((11.15, 1.22), STRUT + "books", size=FINE)
    c.text((11.15, 5.62), STRUT + "books", size=FINE)
    c.text((8.65, 2.0), STRUT + "dish and tray", size=FINE)
    c.text((10.4, 0.45), STRUT + "the table", size=FINE)


@figure("f5-06-lab-row-of-pixels", size=(FULL, 2.7), kind="graph",
        alt="Left: a blue drop, seen from above, dark in the middle and pale at the rim, with a straight row of 17 small circles through it. In the middle: the red numbers along the row, 230 at both ends and 90 in the middle. Right: 255 "
            "minus the number, a bump on a floor of 25.")
def lab_row(c):
    page(c, FULL, 2.7)
    x = np.linspace(-4, 4, 17)
    signal = np.round(23 + 142 * np.exp(-((x / 1.35) ** 2) / 2))
    red = 255 - signal
    assert (red[0], red.min(), signal[0]) == (230, 90, 25), red
    cx, cy, k = 2.25, 3.95, 0.47
    c.circle((cx, cy), 2.1, color=INK, width=1.1, fill="white")
    for r in np.linspace(4.0, 0.25, 14):                                          # the drop, ring by ring
        c.circle((cx, cy), r * k, color=None, fill=tint(DYE, float(1 - 0.9 * np.exp(-((r / 1.35) ** 2) / 2))))
    for u in x:
        c.circle((cx + u * k, cy), 0.075, color=INK, width=0.8, fill="white")
    c.text((cx, 1.3), STRUT + "17 places in a row")
    for x0, y, words in ((5.55, red, "number for red"), (9.95, signal, r"255 $-$ number")):
        p = Plot(c, (x0, 1.9, x0 + 3.35, 5.9), (-4.3, 4.3), (0, 255))
        if y is signal:
            p.fill(lambda t, y=y: np.interp(t, x, y), lambda t: 0 * t + 25, -4, 4, CHOSEN, 0.8, n=16)
            p.level(25, -4.3, 4.3, color=CHOSEN, width=1.4)
        p.points(x, y, width=0.8, color="muted")
        p.dots(x, y, r=1.8)
        p.axes((), (0, 100, 200), "place", words)
    c.text((7.2, 0.7), STRUT + f"from {red.max():.0f} to {red.min():.0f}", size=FINE)
    c.text((11.6, 0.7), STRUT + f"from {signal.min():.0f} to {signal.max():.0f}", size=FINE)


@figure("f5-06-lab-wider-and-lower", size=(FULL, 2.75), kind="graph",
        alt="Three bumps with the widths 2.4, 3.6 and 7.2 centimetres and the heights 120, 53.3 and 13.3. Above each the round drop that belongs to it, larger and paler each time. The areas of the row are 307, 204 and 102.")
def lab_wider(c):
    page(c, FULL, 2.75)
    p = Plot(c, (0.3, 1.8, 13.2, 4.8), (0, 28.8), (0, 125))
    for at, w, h, area, when in ((3.2, 2.4, 120, 307, "10 s"), (11.2, 3.6, 160 / 3, 204, "1 min"), (22.3, 7.2, 40 / 3, 102, "5 min")):
        s = w / 2.35482
        assert abs(h * s * ROOT2PI - area) < 0.8 and abs(h * s * ROOT2PI * w - 736) < 1
        p.fill(bell(h, at, s), None, at - 3.1 * s if w < 5 else at - 2.2 * s, at + 3.1 * s if w < 5 else at + 2.2 * s, CHOSEN, 0.75)
        p.curve(bell(h, at, s), at - 3.1 * s if w < 5 else at - 2.2 * s, at + 3.1 * s if w < 5 else at + 2.2 * s, width=1.4)
        p.level(h / 2, at - w / 2, at + w / 2, color=LOST, width=1.6)
        u = p.at(at, 0)[0]
        for r in np.linspace(2.0, 0.2, 10):
            c.circle((u, 5.55), r * s * 0.33 / 1.5, color=None, fill=tint(DYE, float(1 - 0.95 * (h / 120) ** 0.5 * np.exp(-(r ** 2) / 2))))
        c.text((u, 1.35), STRUT + when)
        c.text((u, 0.8), STRUT + f"width {w:g} cm", color=LOST)
        c.text((u, 0.3), STRUT + f"area {area}", color=CHOSEN)
    p.axes(left=False)


def near(x, y, at):
    k = int(np.argmin(np.abs(x - at)))
    return float(y[k - 2:k + 3].mean())


def three(name):
    """The areas with a straight floor, a level one and zero, between 4.7 and 5.2 min, and the two feet."""
    x, y = record(name)
    left, right = near(x, y, 4.7), near(x, y, 5.2)
    m = np.nonzero(((x[1:] + x[:-1]) / 2 >= 4.7) & ((x[1:] + x[:-1]) / 2 <= 5.2))[0]      # strips with their middle inside, as in the program
    t, v = x[m[0]:m[-1] + 2], y[m[0]:m[-1] + 2]
    return strips(t, v - line(4.7, left, 5.2, right)(t)), strips(t, v - right), strips(t, v), left, right


@figure("f5-06-real-three-floors", size=(FULL, 3.35), kind="graph",
        alt="Left: the real peak at 0.10 milligram per millilitre from 4.6 to 5.4 minutes, cut off at 40 thousand counts, with a straight, a level and a zero floor between 4.7 and 5.2 minutes. The areas are 11699, 12902 and 18530. Right: area "
            "divided by concentration for the four standards. With the straight floor the four values stay between 117 and 124 thousand. With zero they climb from 132 to 185 thousand for the weakest solution.")
def real(c):
    page(c, FULL, 3.35)
    names = ("1.00", "0.50", "0.25", "0.10")
    seen = {n: three("standard-" + n) for n in names}
    a, b, z, left, right = seen["0.10"]
    x, y = record("standard-0.10")
    assert abs(a - 11699) < 1.5 and abs(b - 12902) < 1.5 and abs(z - 18530) < 1.5, (a, b, z)
    k = (x > 4.58) & (x < 5.42)
    p = Plot(c, (1.05, 1.15, 6.7, 7.6), (4.6, 5.4), (0, 41))
    v = np.minimum(y[k] / 1000, 40.6)
    f = lambda t: np.interp(t, x[k], v)
    g = lambda t: line(4.7, left / 1000, 5.2, right / 1000)(t)
    p.fill(f, g, 4.7, 5.2, CHOSEN, 0.85)
    p.fill(g, lambda t: 0 * t + right / 1000, 4.7, 5.2, LOST, 0.45, n=2)
    p.fill(lambda t: 0 * t + right / 1000, None, 4.7, 5.2, RAW, 0.75, n=2)
    t = np.linspace(4.6, 5.4, 8001)
    w = np.interp(t, x, y) / 1000
    for side in (t < 4.93, t > 4.93):
        q = side & (w < 40.6)
        p.points(t[q][::10], w[q][::10], width=1.6)
    p.curve(g, 4.7, 5.2, color=CHOSEN, width=1.8, n=2)
    p.level(right / 1000, 4.7, 5.2, color=LOST, width=1.6)
    p.level(0, 4.7, 5.2, color=RAW, width=2.4)
    p.axes((4.6, 4.8, 5.0, 5.2, 5.4), (0, 10, 20, 30, 40), "time in min", "signal in thousands of counts", fx="{:.1f}")
    p.text(5.38, 34, "straight", CHOSEN, "left")
    p.text(5.38, 31.4, "11 699", CHOSEN, "left")
    p.text(5.38, 26.5, "level", LOST, "left")
    p.text(5.38, 23.9, "12 902", LOST, "left")
    p.text(5.38, 19, "zero", RAW, "left")
    p.text(5.38, 16.4, "18 530", RAW, "left")
    q = Plot(c, (8.35, 1.15, 13.1, 7.6), (0, 1.08), (100, 200))
    for j, (col, words, at) in enumerate(((RAW, "zero", 0.3), (LOST, "level", 0.0), (CHOSEN, "straight", 0.0))):
        pick = {0: 2, 1: 1, 2: 0}[j]
        v = [seen[n][pick] / float(n) / 1000 for n in names]
        q.points([float(n) for n in names], v, color=col, width=1.0, dash="dotted")
        q.dots([float(n) for n in names], v, r=2.6, color=col)
    q.axes((0, 0.25, 0.5, 0.75, 1), (100, 120, 140, 160, 180, 200), "concentration in mg/mL", "area per mg/mL, in thousands", grid=True)
    q.text(0.17, 178, "zero", RAW, "right")
    q.text(0.13, 131, "level", LOST, "right")
    q.text(0.42, 112, "straight", CHOSEN, "right")
