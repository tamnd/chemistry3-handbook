"""E3, Chapter 3: a path of temperature for form V, two melts with and without seed, the grey film, three coolings to compare, and the common mistake about one melting point."""

from _e3_03 import (BAR, BAR_LIGHT, DULL, FAT_LIGHT, FORMS, FULL, GREY, HOT, INK, Plot, card, figure, head, np, page, rect, tint, words)

BLUE, VIOLET, OCHRE = "#0369A1", "#7C3AED", "#B45309"      # alpha, beta prime, beta
KIND = {"II": BLUE, "III": VIOLET, "IV": VIOLET, "V": OCHRE}


def smooth(points, n=60):
    """A path through corners, each corner a little rounded: two passes of a running mean over a fine line."""
    xs, ys = zip(*points)
    x = np.linspace(xs[0], xs[-1], 500)
    y = np.interp(x, xs, ys)
    k = np.ones(17) / 17
    for _ in range(2):
        y = np.convolve(np.pad(y, 8, mode="edge"), k, mode="valid")
    return x, y


def melting_lines(p, right, names=("II", "III", "IV", "V")):
    t = dict(FORMS)
    for name in names:
        p.level(t[name], 0, right, KIND[name], 0.9, "dotted")
        up = {"II": -0.9, "III": 0.0, "IV": 0.8}.get(name, 0)
        p.text(right + 1, t[name] + up, f"{name} melts", KIND[name], "right")


@figure("e3-03-tempering-curve", size=(FULL, 3.2), kind="graph",
        alt="A path of temperature against time with four parts. It begins at 50 degrees, where all is liquid. It falls to 27 degrees, just below the melting points of forms IV and V. "
            "It goes up to 31.5 degrees, above form IV and below form V. Then it falls slowly to 18 degrees. Dotted lines mark the melting points of forms II, III, IV and V.")
def tempering(c):
    page(c, FULL, 3.2)
    p = Plot(c, (1.5, 0.95, 11.4, 7.4), (0, 100), (14, 54))
    p.axes((), (20, 30, 40, 50), "time (not to scale)", "temperature (°C)")
    melting_lines(p, 100)
    x, y = smooth([(0, 50), (16, 50), (34, 27), (50, 27), (58, 31.5), (76, 31.5), (100, 18)])
    p.points(x, y, INK, 2.8)
    p.text(8, 52.4, "1  all melted", HOT)
    p.text(41, 24.2, "2  seeds of IV and V", VIOLET)
    p.text(68, 36.0, "3  only V is left", OCHRE)
    p.text(86, 17.0, "4  V grows", OCHRE)


@figure("e3-03-check-which-form", size=(FULL, 2.9), kind="graph",
        alt="Three paths of temperature against time. All begin at 50 degrees. A falls straight to 18 degrees. B falls to 27 degrees, goes up to 31.5 and falls to 18. C falls to 27 degrees, goes up to 37 and falls to 18. "
            "Dotted lines mark 27.5 degrees, where form IV melts, and 33.8 degrees, where form V melts.")
def which(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.5, 0.95, 11.4, 6.6), (0, 100), (14, 54))
    p.axes((), (20, 30, 40, 50), "time (not to scale)", "temperature (°C)")
    melting_lines(p, 100, ("IV", "V"))
    for corners, ink, dash, name, at in (([(0, 50), (10, 50), (30, 18), (100, 18)], BLUE, "solid", "A", (17.5, 32.5)),
                                         ([(0, 50), (14, 50), (36, 27), (48, 27), (56, 31.5), (76, 31.5), (98, 18)], OCHRE, "solid", "B", (72, 29.2)),
                                         ([(0, 50), (14, 50), (36, 27), (48, 27), (60, 37), (78, 37), (100, 18)], HOT, "dashed", "C", (69, 39.4))):
        x, y = smooth(corners)
        p.points(x, y, ink, 2.2, dash)
        p.text(*at, name, ink)


def plate(c, x, y, a, long, thick, ink):
    u = np.array([np.cos(a), np.sin(a)]) * long / 2
    v = np.array([-np.sin(a), np.cos(a)]) * thick / 2
    m = np.array([x, y])
    c.polygon([tuple(m - u - v), tuple(m + u - v), tuple(m + u + v), tuple(m - u + v)], fill=ink, color="white", width=0.5)


@figure("e3-03-cool-with-and-without-seed", size=(FULL, 3.5), kind="particles",
        alt="Two rows with three fields each. Above, a melt with no seed is cooled fast. Many small violet crystals of form IV come in all directions, and the solid is a loose heap of them. "
            "Below, a melt with a few ochre grains of form V. New layers grow on these grains, and the solid is made of long ochre crystals that lie close together.")
def two_melts(c):
    page(c, FULL, 3.5)
    g = np.random.default_rng(8)
    wide, high = 3.55, 3.0
    for row, (y, name, ink) in enumerate(((4.75, "no seed", VIOLET), (1.0, "with seed", OCHRE))):
        words(c, 1.95, y + high / 2, name, "left", ink)
        for k in range(3):
            x = 2.15 + 3.8 * k
            rect(c, x, y, x + wide, y + high, FAT_LIGHT, None)
            if row == 0 and k > 0:
                for i in range(6):
                    for j in range(5):
                        if k == 1 and (i + j) % 2:
                            continue
                        plate(c, x + 0.35 + 0.57 * i + g.uniform(-0.06, 0.06), y + 0.32 + 0.58 * j + g.uniform(-0.06, 0.06), g.uniform(0, 3.14), 0.5 if k == 2 else 0.34, 0.15, ink)
            if row == 1:
                for i, (u, v) in enumerate(((0.95, 0.5), (2.55, 1.0), (1.05, 1.5), (2.5, 2.0), (1.0, 2.5))):
                    if k == 2:
                        continue
                    plate(c, x + u, y + v, 0.0, (0.3, 1.1)[k], (0.15, 0.24)[k], ink)
                if k == 2:
                    for j in range(8):
                        shift = 0.0 if j % 2 else 0.62
                        for a, b in ((0.08, 0.08 + 1.1 + shift), (0.16 + 1.1 + shift, 3.47)):
                            rect(c, x + a, y + 0.09 + 0.355 * j, x + b, y + 0.09 + 0.355 * j + 0.3, ink, "white", 0.4)
    for k, said in enumerate(("melt", "after a short time", "solid")):
        words(c, 2.15 + 3.8 * k + wide / 2, 8.15, said, color=GREY)


def ray(c, p, q, ink=HOT, dash="solid"):
    c.arrow(p, q, color=ink, width=1.1, dash=dash)


@figure("e3-03-bloom", size=(FULL, 2.6), kind="drawing",
        alt="Two cuts through the skin of a bar. Left, the surface is flat, and three rays of light that come from the left leave side by side to the right. "
            "Right, pale crystals of fat have grown out of the surface, and the three rays leave in many directions.")
def bloom(c):
    page(c, FULL, 2.6)
    for x, bad in ((0.1, False), (7.0, True)):
        rect(c, x, 0.9, x + 6.3, 2.6, BAR if not bad else tint(BAR, 0.12), None)
        if bad:
            for u, w, h, lean in ((0.5, 0.5, 0.75, 0.1), (1.05, 0.4, 0.5, -0.1), (1.75, 0.55, 1.0, 0.15), (2.45, 0.45, 0.6, 0.1), (3.0, 0.5, 0.9, -0.2), (3.65, 0.4, 0.55, 0.1), (4.25, 0.55, 1.05, -0.1), (4.95, 0.45, 0.6, 0.15), (5.55, 0.5, 0.85, -0.15)):
                c.polygon([(x + u - w / 2, 2.45), (x + u + w / 2, 2.45), (x + u + w / 4 + lean, 2.6 + h), (x + u - w / 5 + lean, 2.6 + 0.82 * h)], fill="#EADFD3", color=DULL, width=0.8)
        for k in range(3):
            hit = np.array([x + 2.3 + 0.85 * k, 2.66]) if not bad else np.array([(x + 1.72, 3.55), (x + 3.0, 3.42), (x + 4.3, 3.6)][k])
            start = hit + np.array([-1.9, 2.6]) * (1 if not bad else 0.72)
            ray(c, tuple(start), tuple(hit))
            if not bad:
                ray(c, tuple(hit), tuple(hit + np.array([1.9, 2.6])))
            else:
                for a in ((100, 60, 20), (140, 88, 40), (75, 35, 8))[k]:
                    d = 1.35 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
                    ray(c, tuple(hit), tuple(hit + d), "#D97706")
        words(c, x + 3.15, 0.4, "flat: the bar shines" if not bad else "crystals of fat: the bar looks grey")


@figure("e3-03-error-one-melting-point", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of the solid share against the temperature. Left, what many people expect: 100 percent up to 34 degrees and then a fall to zero in one step. "
            "Right, what a mixture with several crystal forms does: a slope that begins near 15 degrees and ends near 36 degrees.")
def error(c):
    page(c, FULL, 2.6)
    t = np.linspace(5, 45, 300)
    for x, said, ink in ((1.35, "what many people expect", GREY), (8.1, "what a fat does", OCHRE)):
        p = Plot(c, (x, 1.15, x + 5.1, 4.9), (5, 45), (0, 105))
        p.axes((10, 20, 30, 40), (0, 50, 100), "temperature (°C)", r"solid share (\%)")
        if x < 5:
            p.points([5, 34, 34, 45], [100, 100, 0, 0], ink, 2.6)
        else:
            s = sum(w / (1 + np.exp((t - m) / 1.5)) for w, m in ((0.15, 17), (0.2, 23), (0.3, 27), (0.35, 32.5)))
            p.points(t, 100 * s, ink, 2.6)
        words(c, x + 2.55, 6.1, said, color=ink)
