"""P9, Chapter 8: the opening and the figures of the first section, about an acid that lives for nanoseconds."""

from _p9_nap import (
    ACID,
    BAD,
    BASE,
    FILL,
    FINE,
    FULL,
    GREY,
    HEAT,
    INK,
    LIGHT,
    PALE,
    STAR,
    Plot,
    W,
    bold,
    card,
    cloud,
    figure,
    hue,
    hydronium,
    light,
    math,
    naphthol,
    np,
    page,
    rows,
    star,
    tint,
    wavy,
    words,
)

COLOURS = "real"

DYES = {r["dye"]: {k: float(v) for k, v in r.items() if k != "dye"} for r in rows("acids-in-light", "extract", "four-dyes.csv")}
NAP = DYES["2-naphthol"]
assert (NAP["acid_absorbs"], NAP["base_absorbs"], NAP["acid_glows"], NAP["base_glows"], NAP["pka"], NAP["pka_star"]) == (329, 350, 360, 425, 9.5, 2.8)


def watch(c, x, y, r, share, color):
    """A stopwatch with the share of one turn filled."""
    c.circle((x, y), r, color=INK, fill="white", width=1.2)
    c.segment((x, y + r), (x, y + 1.25 * r), color=INK, width=2.4)
    if share > 0:
        t = np.linspace(math.pi / 2, math.pi / 2 - 2 * math.pi * share, 40)
        c.polygon([(x, y), *((x + 0.86 * r * math.cos(u), y + 0.86 * r * math.sin(u)) for u in t)], fill=tint(color, 0.55), color=None)
    a = math.pi / 2 - 2 * math.pi * share
    c.segment((x, y), (x + 0.86 * r * math.cos(a), y + 0.86 * r * math.sin(a)), color=INK, width=1.3)


def dye(c, x, y, excited=False, proton=True):
    """Pyranine as a sketch: a flat body with an oxygen, and a proton on it or beside it."""
    card(c, x - 1.15, y - 0.42, x + 0.35, y + 0.42, color=STAR if excited else INK, fill=tint(STAR, 0.7) if excited else tint(GREY, 0.75), width=1.3)
    words(c, x - 0.4, y, "dye")
    c.segment((x + 0.35, y), (x + 0.6, y), color=INK, width=1.4)
    c.circle((x + 0.85, y), 0.25, color=INK, fill=tint(BAD, 0.7), width=0.9)
    words(c, x + 0.85, y, "O", size=FINE)
    if proton:
        c.circle((x + 1.28, y), 0.2, color=INK, fill="white", width=0.9)
        words(c, x + 1.28, y, "H", size=FINE)
    if excited:
        star(c, x - 1.15, y + 0.42, 0.2)


@figure("p9-08-opening-a-short-acid", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="Three fields with one dye molecule each. In the dark the molecule holds its proton. After a flash it is excited, and the proton sits on the water beside it, within a tenth of a nanosecond. Some nanoseconds later the molecule is dark again and the proton is back.")
def opening(c):
    """P9, Chapter 8, fig:nap-opening."""
    page(c, FULL, 2.45)
    heads = ("in the dark", "after the flash", "dark again")
    times = (("for hours, for years",), ("within 0.1 ns",), ("some nanoseconds later",))
    for k in range(3):
        x = 0.05 + 4.5 * k
        card(c, x, 0.1, x + 4.35, 6.1)
        words(c, x + 2.17, 5.7, bold(heads[k]))
        dye(c, x + 1.75, 3.3, excited=k == 1, proton=k != 1)
        words(c, x + 2.17, 0.5, times[k][0])
    watch(c, 2.22, 1.5, 0.5, 0, STAR)
    watch(c, 6.72, 1.5, 0.5, 0.025, STAR)
    watch(c, 11.22, 1.5, 0.5, 0.92, STAR)
    words(c, 2.22, 4.5, "the proton stays", color=GREY)
    # the photon and the proton that has gone
    light(c, (5.2, 5.25), (5.9, 3.85), color=LIGHT)
    words(c, 5.65, 4.95, "light", pos="right", color=LIGHT)
    hydronium(c, 8.35, 4.45)
    words(c, 8.72, 4.98, "on water", pos="left", color=BASE)
    c.arrow((7.4, 3.5), (8.05, 4.2), color=BASE, width=1.5)
    # the proton comes back
    c.arrow((13.0, 4.5), (12.6, 3.6), color=BASE, width=1.5)
    words(c, 12.85, 4.75, "the proton comes back", pos="left", color=BASE)


@figure("p9-08-three-views-photoacid", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Left: a beaker with a clear solution that glows violet where light enters. Middle: a molecule of 2-naphthol with a star, whose proton goes to a water molecule. Right: two energy maps. The acid takes 329 and glows at 360 nanometres. The base takes 350 and glows at 425 nanometres, with shorter arrows.")
def views(c):
    """P9, Chapter 8, fig:nap-three-views."""
    page(c, FULL, 2.7)
    # the glass
    c.polygon([(0.75, 1.5), (2.95, 1.5), (2.95, 4.0), (0.75, 4.0)], fill=tint("#7DB7E8", 0.88), color=None)
    c.polygon([(0.75, 2.45), (2.95, 2.45), (2.95, 3.05), (0.75, 3.05)], fill=tint(hue(425), 0.55), color=None)
    c.path([(0.75, 4.9), (0.75, 1.5), (2.95, 1.5), (2.95, 4.9)], color=INK, width=1.6)
    c.segment((0.75, 4.0), (2.95, 4.0), color=INK, width=0.8)
    light(c, (0.05, 2.75), (0.72, 2.75), color=LIGHT)
    words(c, 1.85, 3.45, "violet glow", color=hue(425))
    words(c, 1.85, 0.5, "a glass")
    # the molecule
    o, _ = naphthol(c, 5.05, 2.9, 0.6, proton=False)
    star(c, 4.05, 4.05, 0.24)
    c.arrow((o[0] + 0.25, o[1] + 0.12), (o[0] + 0.95, o[1] + 0.7), color=BASE, width=1.6)
    words(c, o[0] + 0.72, o[1] - 0.1, "H$^+$", color=BASE)
    words(c, o[0] + 0.75, o[1] + 1.05, "H$_2$O", color=INK)
    words(c, 5.6, 0.5, "a molecule in light")
    # the two maps, heights from the mean energies of the maxima
    base, scale = 1.5, 3.6 / 364
    for x, name, a, g, color in ((8.9, "acid", NAP["acid_absorbs"], NAP["acid_glows"], ACID), (11.4, "base", NAP["base_absorbs"], NAP["base_glows"], BASE)):
        up, down = 119626.5656 / a, 119626.5656 / g
        c.segment((x - 0.25, base), (x + 1.75, base), color=INK, width=2.2)
        c.segment((x - 0.25, base + scale * up), (x + 0.65, base + scale * up), color=INK, width=0.8)
        c.segment((x + 0.65, base + scale * down), (x + 1.75, base + scale * down), color=INK, width=2.2)
        light(c, (x + 0.2, base), (x + 0.2, base + scale * up - 0.02), color=LIGHT)
        light(c, (x + 1.25, base + scale * down), (x + 1.25, base + 0.03), color=color)
        words(c, x + 0.75, base + scale * 364 + 0.75, bold(name), color=color)
        words(c, x + 0.25, base + scale * up + 0.27, f"{a:.0f} nm", color=LIGHT, size=FINE)
        words(c, x + 1.38, 2.25, f"{g:.0f}", pos="right", color=color, size=FINE)
        words(c, x + 1.38, 1.85, "nm", pos="right", color=color, size=FINE)
    words(c, 10.9, 0.5, "two maps")


@figure("p9-08-where-the-charge-goes", size=(FULL, 2.2), aspect="auto", kind="orbital",
        alt="Two drawings of 2-naphthol. In the dark a cloud lies on the rings and a dense one on the oxygen. In light the cloud on the oxygen is thinner and the one on the far ring is thicker, and the bond to the proton is drawn thin.")
def charge(c):
    """P9, Chapter 8, fig:nap-charge. A drawing, not a computation."""
    page(c, FULL, 2.2)
    for x, name, on, far in ((3.0, "in the dark", 0.45, 0.88), (9.9, "in light", 0.86, 0.56)):
        h = 0.72 * math.cos(math.pi / 6)
        o, _ = naphthol(c, x, 2.75, 0.72)
        cloud(c, ((x - h, 2.75, 1.2, far), (x + h, 2.75, 1.2, far), (*o, 0.55, on)), ACID)
        words(c, x, 5.2, bold(name))
    star(c, 8.3, 4.35, 0.24)
    words(c, 3.0, 0.8, "much of the cloud on the oxygen")
    words(c, 9.9, 0.8, "less on the oxygen, more on the rings")
    light(c, (6.0, 2.75), (7.6, 2.75), color=LIGHT)
    words(c, 6.75, 3.15, "a photon", color=LIGHT)
    words(c, W - 0.05, 0.22, "a drawing, not a computation", pos="left", color=GREY, size=FINE)


@figure("p9-08-not-hotter-but-other", size=(FULL, 2.3), aspect="auto", kind="orbital",
        alt="Left, a hot molecule of 2-naphthol: grey marks beside it show that it shakes, and its cloud is the old one. Right, an excited molecule: no marks of shaking, a star, and a cloud that has moved from the oxygen to the rings.")
def hot(c):
    """P9, Chapter 8, fig:nap-not-hotter."""
    page(c, FULL, 2.3)
    card(c, 0.05, 0.1, 6.6, 5.75)
    card(c, 6.85, 0.1, W - 0.05, 5.75)
    for x, name, on, far in ((3.0, "hot", 0.45, 0.88), (9.7, "excited", 0.86, 0.56)):
        h = 0.62 * math.cos(math.pi / 6)
        o, _ = naphthol(c, x, 2.9, 0.62)
        cloud(c, ((x - h, 2.9, 1.03, far), (x + h, 2.9, 1.03, far), (*o, 0.48, on)), ACID, layer=FILL)
        words(c, x + 0.3, 5.3, bold(name), color=HEAT if name == "hot" else STAR)
    star(c, 8.35, 4.2, 0.24)
    for p, q in (((1.05, 3.9), (0.4, 4.5)), ((1.05, 1.95), (0.4, 1.35)), ((3.0, 1.75), (3.0, 1.2)), ((3.0, 4.0), (3.0, 4.75)), ((4.6, 2.3), (5.4, 1.7))):
        wavy(c, p, q, turns=2, amp=0.07)
    words(c, 3.3, 0.55, "the old cloud, and it shakes")
    words(c, 10.0, 0.55, "a new cloud, and it is calm")


@figure("p9-08-error-a-hot-molecule", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="A table with two columns. The sentence that it is a hot molecule lets one expect the same acid, only quicker, a different result in a warmer glass, and no change of the colour of the glow. The sentence that it is another molecule lets one expect a new acid constant, a new partner and a second glow.")
def errors(c):
    """P9, Chapter 8, fig:nap-error-hot."""
    page(c, FULL, 2.15)
    xs = (0.15, 3.35, 8.45)
    words(c, xs[1], 5.0, bold("it is a hot molecule"), pos="right", color=BAD)
    words(c, xs[2], 5.0, bold("it is another molecule"), pos="right", color=BASE)
    table = (("the acid", "the same, only quicker", "a much stronger one"), ("a warmer glass", "does the same as light", "moves p$K_\\mathrm{a}$ a little"), ("the glow", "one colour", "two colours, two forms"), ("the partners", "the old ones, sooner", "new ones"))
    for k, row in enumerate(table):
        y = 4.05 - 0.92 * k
        c.segment((0.1, y + 0.46), (W - 0.1, y + 0.46), color=PALE, width=0.8)
        for x, s in zip(xs, row, strict=True):
            words(c, x, y, s, pos="right", color=GREY if x == xs[0] else INK)
    words(c, W - 0.1, 0.35, "seen in the glass: the right side", pos="left", color=BASE)


def base_in_glow(ph, k, pka=NAP["pka"], star_=NAP["pka_star"]):
    """The share of the base in the glow, when the light goes to both forms alike. k is the number of losses of a proton in one lifetime."""
    ph = np.asarray(ph, float)
    a = 1 / (1 + 10 ** (ph - pka))
    back = k * 10 ** (star_ - ph)
    return ((1 - a) * (1 + k) + a * k) / (1 + k + back)


@figure("p9-08-two-glows-of-naphthol", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The share of the base from 0 to 1 against the pH from 0 to 12. A grey dashed curve, the share in the dark, rises at pH 9.5. Three green curves, the share in the glow, rise near pH 3 to a flat piece of 0.09, 0.50 or 0.91 and then to 1 near pH 9.5.")
def two_glows(c):
    """P9, Chapter 8, fig:nap-two-glows. K = 0.1, 1 and 10 losses in one lifetime."""
    page(c, FULL, 2.75)
    p = Plot(c, (1.2, 1.15, 10.2, 6.1), (0, 12), (0, 1))
    p.axes(xticks=range(0, 13, 2), yticks=(0, 0.25, 0.5, 0.75, 1), xlabel="pH", ylabel="share of the base")
    p.curve(lambda x: 1 / (1 + 10 ** (NAP["pka"] - x)), color=GREY, width=1.6, dash="dashed")
    for k in (0.1, 1, 10):
        p.curve(lambda x, k=k: base_in_glow(x, k), color=BASE, width=2.0)
        flat = float(base_in_glow(6.15, k))
        assert abs(flat - k / (1 + k)) < 2e-3
        words(c, p.at(6.2 if k < 1 else 6.75, 0)[0], p.at(0, flat)[1] + 0.27, f"{k:g} in one lifetime", color=BASE, size=FINE)
    for v, s, y in ((NAP["pka_star"], "p$K_\\mathrm{a}^*$ = 2.8", 0.97), (NAP["pka"], "p$K_\\mathrm{a}$ = 9.5", 0.05)):
        p.upright(v)
        p.text(v + 0.12, y, s, color=GREY, pos="right")
    for y, s, col in ((5.6, "what glows", BASE), (3.6, "what takes", GREY), (3.15, "the light,", GREY), (2.7, "in the dark", GREY)):
        words(c, 10.4, y, s, pos="right", color=col)
    words(c, W - 0.05, 0.3, "model", pos="left", color=GREY)


def band(x, m, s=16.0):
    """A band of the glow with a longer tail to the red."""
    x = np.asarray(x, float)
    return np.where(x < m, np.exp(-((x - m) ** 2) / (2 * s * s)), np.exp(-((x - m) ** 2) / (2 * (1.6 * s) ** 2)))


@figure("p9-08-check-which-form-shone", size=(FULL, 2.1), aspect="auto", kind="spectrum",
        alt="Three small spectra from 350 to 600 nanometres. Glass A has one band at 400 nanometres. Glass B has a tiny band at 400 and a large one at 500. Glass C has two bands of the same height.")
def forms(c):
    """P9, Chapter 8, fig:nap-check-form. Invented."""
    page(c, FULL, 2.1)
    for k, (name, a, b) in enumerate((("A", 1.0, 0.0), ("B", 0.07, 0.93), ("C", 0.5, 0.5))):
        x0 = 0.45 + 4.5 * k
        p = Plot(c, (x0, 1.1, x0 + 3.85, 4.35), (350, 600), (0, 1.05))
        p.axes(xticks=(400, 500, 600), xlabel="nm")
        p.curve(lambda x, a=a, b=b: a * band(x, 400) + b * band(x, 500), color=INK, width=2.0)
        words(c, x0 + 1.9, 4.9, bold("Glass " + name))
    words(c, 0.2, 4.6, "glow", pos="right", color=GREY)
