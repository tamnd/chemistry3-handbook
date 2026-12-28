"""E3, Chapter 3: forks in stacks of two and three chains, the six forms of cocoa butter, and the stairs of stability."""

from _e3_03 import (BACKBONE, BENT, DULL, FAT_LIGHT, FORMS, FULL, GREY, HOT, INK, STRAIGHT, TRANS, WATER, Plot, card, figure, fork, head, math, np, page, rect, rod, tint, words)


def molecule(c, x, y, up, long, lean_out, lean_in, gap=0.085, width=1.8, kink=0.03):
    """A fork with its own lean for the outer pair and for the middle chain. A lean is the shift of the end to the right."""
    for d in (-gap, gap):
        rod(c, (x + d, y), (x + d + lean_out, y + up * long), STRAIGHT, width)
    c.path([(x, y), (x + lean_in / 2 + kink, y - up * long / 2), (x + lean_in, y - up * long)], color=BENT, width=width)
    c.segment((x - gap, y), (x + gap, y), color=BACKBONE, width=width + 0.8)


def two(c, x0, y0, n, step, long, style, width=1.8):
    """A layer that is two chains thick. style: "straight" (upright), "zigzag" (each half leans the other way), "tilted" (one lean)."""
    k = 0.32 * long
    for j in range(n):
        up = 1 if j % 2 == 0 else -1
        top, low = {"straight": (0, 0), "zigzag": (k, k), "tilted": (k, -k)}[style]          # the shift of an upper and of a lower chain end
        out, inn = (top, low) if up > 0 else (low, top)
        molecule(c, x0 + j * step, y0 + long, up, long * 0.95, out, inn, step / 3, width)


def three(c, x0, y0, n, step, long, width=1.8, lean=0.32):
    """A layer that is three chains thick: straight pairs outside, bent chains together in the middle. All lean one way."""
    k = lean * long
    for j in range(n):
        if j % 2 == 0:
            molecule(c, x0 + j * step + 0.5 * k, y0 + 2 * long, 1, long * 0.95, k, -k, step / 2, width)
        else:
            molecule(c, x0 + j * step - 0.5 * k, y0 + long, -1, long * 0.95, -k, k, step / 2, width)


def measure(c, x, y0, y1, said, side="right"):
    c.segment((x, y0), (x, y1), color=INK, width=1.0)
    for y in (y0, y1):
        c.segment((x - 0.1, y), (x + 0.1, y), color=INK, width=1.0)
    words(c, x + (0.2 if side == "right" else -0.2), (y0 + y1) / 2, said, side)


@figure("e3-03-tuning-forks", size=(FULL, 2.7), kind="drawing",
        alt="Left, one fat molecule drawn as a tuning fork: two straight chains go up, and one bent chain goes down. Middle, forks that point up and down in turns make a layer two chains thick, 4.5 nanometres. "
            "Right, the bent chains of two rows of forks lie together in the middle, with straight pairs above and below. This layer is three chains thick, 6.4 nanometres.")
def forks(c):
    page(c, FULL, 2.7)
    fork(c, 1.35, 3.2, 1, 1.7, 0.2, 0.0, 3.0, kink=0.09)
    words(c, 1.35, 5.3, "straight pair", color=STRAIGHT)
    words(c, 1.35, 1.05, "bent chain", color=BENT)
    two(c, 3.7, 1.65, 7, 0.47, 1.45, "zigzag", 2.2)
    measure(c, 7.4, 1.65, 4.55, "4.5 nm")
    words(c, 5.5, 5.8, "two chains thick")
    words(c, 5.5, 0.5, "form IV", color=GREY)
    three(c, 9.0, 1.0, 8, 0.36, 1.4, 2.2)
    measure(c, 12.45, 1.0, 5.2, "6.4 nm")
    words(c, 10.7, 5.8, "three chains thick")
    words(c, 10.7, 0.5, "form V", color=GREY)


KIND = {"I": ("α, cold", "straight"), "II": ("α", "straight"), "III": ("β′", "zigzag"), "IV": ("β′", "zigzag"), "V": ("β", "three"), "VI": ("β", "three")}
SHADE = {"I": "#0369A1", "II": "#0369A1", "III": "#7C3AED", "IV": "#7C3AED", "V": "#B45309", "VI": "#B45309"}


@figure("e3-03-six-ways-to-pack", size=(FULL, 3.3), kind="crystal",
        alt="Six panels with the same molecules packed in six ways. Forms I and II, melting at 17.3 and 23.3 degrees, have upright chains in layers two chains thick. "
            "Forms III and IV, 25.5 and 27.5 degrees, have chains that lean one way in one half of the layer and the other way in the other half. "
            "Forms V and VI, 33.8 and 36.3 degrees, have layers three chains thick, and all chains lean the same way.")
def six(c):
    page(c, FULL, 3.3)
    for j, (name, t) in enumerate(FORMS):
        x = 0.1 + 2.24 * j
        ink = SHADE[name]
        card(c, x, 0.9, x + 2.05, 6.75, ink, tint(ink, 0.95))
        head(c, x + 1.02, 7.2, name, ink)
        kind, style = KIND[name]
        words(c, x + 1.02, 6.3, kind, color=ink)
        if style == "three":
            tight = 0.31 if name == "VI" else 0.33
            three(c, x + 0.5, 1.35, 4, tight, 1.45, lean=0.22)
        else:
            step = {"I": 0.42, "II": 0.45, "III": 0.38, "IV": 0.36}[name]
            two(c, x + (0.36 if style == "straight" else 0.24), 2.1, 4, step, 1.5, style)
        words(c, x + 1.02, 0.42, f"{t:g} °C")


@figure("e3-03-stairs-of-stability", size=(FULL, 2.8), kind="energy-profile",
        alt="An energy line from left to right. The melt stands highest. A low hill leads to form alpha, a higher hill to beta prime, and the highest hill to beta, which lies lowest. A dashed line shows the direct way from the melt to beta over one high hill.")
def stairs(c):
    page(c, FULL, 2.8)
    p = Plot(c, (0.9, 0.9, 13.3, 6.3), (0, 100), (0, 100))
    p.axes((), (), "", "free energy at 20 °C")
    x = np.linspace(0, 97, 600)
    base = 80 - 18 / (1 + np.exp(-(x - 17.5) / 1.6)) - 20 / (1 + np.exp(-(x - 42) / 1.6)) - 28 / (1 + np.exp(-(x - 69) / 1.6))
    bump = 11 * np.exp(-((x - 13.0) / 3.2) ** 2) + 21 * np.exp(-((x - 38.5) / 3.6) ** 2) + 34 * np.exp(-((x - 65.0) / 4.2) ** 2)
    p.points(x, base + bump, INK, 2.4)
    d = np.linspace(8, 74, 200)
    p.points(d, 80 - 66 * (1 / (1 + np.exp(-(d - 60) / 4))) + 34 * np.exp(-((d - 42) / 13) ** 2) * 0.55, GREY, 1.2, "dashed")
    p.text(4, 87, "melt", HOT)
    p.text(27, 55, "α", "#0369A1")
    p.text(51, 35, "β′", "#7C3AED")
    p.text(86, 7, "β", "#B45309")
    p.text(65, 92, "straight to β", GREY, "right")
