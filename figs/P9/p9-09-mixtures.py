"""P9, Chapter 9: what the two forms of a switch take, the streams between them, and the mixture at which they come to rest."""

from _p9_ret import (
    BENT,
    DONE,
    FULL,
    GREY,
    HEAT,
    INK,
    STAR,
    STRAIGHT,
    Plot,
    card,
    figure,
    hue,
    lines,
    math,
    np,
    page,
    photon,
    stream,
    switch,
    tint,
    wavy,
    words,
)

COLOURS = "real"                         # light in its colours
FIRST = next(r for r in switch.table("switch.csv") if r["switch"] == "lab" and r["colour_nm"] == "340")
OWN = {"straight": ((325, 25000, 27), (445, 400, 32)), "bent": ((290, 8500, 38), (437, 1500, 33))}     # middle in nm, height, width: a sketch


def takes(form):
    return lambda x: sum(h * np.exp(-((np.asarray(x) - m) / w) ** 2) for m, h, w in OWN[form])


@figure("p9-09-spectra-of-both-forms", size=(FULL, 2.8), aspect="auto", kind="spectrum",
        alt="Two sketched curves over the wavelength from 270 to 500 nm, with the absorption coefficient on an axis in factors of ten. The straight form has a hill of 25,000 near 325 nm and a low one of 400 near 445. The bent form has 8500 near 290 and 1500 near 437. At a line at 340 nm the straight curve is far above the bent one, at a line at 440 nm it is below.")
def spectra(c):
    """P9, Chapter 9, fig:ret-spectra. The heights are from a review, the widths are ours."""
    page(c, FULL, 2.8)
    p = Plot(c, (1.5, 1.35, 9.9, 6.3), (270, 500), (1, 5))
    p.axes((300, 350, 400, 450, 500), (1, 2, 3, 4, 5), "wavelength, nm", "$\\varepsilon$, L/(mol cm)", fy=lambda v: f"$10^{{{v:g}}}$")
    for nm in (340, 440):
        p.upright(nm, 1, 5, hue(nm), 1.6, "solid")
        p.text(nm + 3, 4.85, f"{nm} nm", color=hue(nm), pos="right")
    for form, color in (("straight", STRAIGHT), ("bent", BENT)):
        f = takes(form)
        p.curve(lambda x, f=f: np.log10(np.maximum(f(x), 1)), color=color, width=1.9)
        p.dots([340, 440], [math.log10(f(340)), math.log10(f(440))], r=2.0, color=color)
    lines(c, 10.2, 5.6, ["\\textbf{at 340 nm} the", "straight form takes", "more photons"], color=STRAIGHT)
    lines(c, 10.2, 3.1, ["\\textbf{at 440 nm} the", "bent form takes", "more photons"], color=BENT)


@figure("p9-09-two-streams-at-rest", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two pools with an upper and a lower arrow between them, in two rows. Upper row: 30 percent are bent. The arrow from the straight to the bent form is wide and the one back is thin. Lower row: 85 percent are bent, and both arrows are equally wide.")
def streams(c):
    """P9, Chapter 9, fig:ret-streams. The widths are the products times the shares."""
    page(c, FULL, 2.7)
    out, back = switch.products(FIRST)
    x = switch.rest(FIRST)
    for y, share, name, more in ((5.1, 0.30, "still on the way", "more go than come"), (2.0, x, "at rest", "as many go as come")):
        for left, part, form, color in ((0.3, 1 - share, "straight", STRAIGHT), (8.0, share, "bent", BENT)):
            c.polygon([(left, y - 1.1), (left + 2.1, y - 1.1), (left + 2.1, y - 1.1 + 2.2 * part), (left, y - 1.1 + 2.2 * part)], fill=tint(color, 0.55), color=None)
            c.path([(left, y + 1.1), (left, y - 1.1), (left + 2.1, y - 1.1), (left + 2.1, y + 1.1)], color=INK, width=1.3)
            words(c, left + 1.05, y - 1.42, f"{form} {100 * part:.0f}\\,\\%")
        a, b = out * (1 - share), back * share
        s = 0.9 / (out * 0.7)
        stream(c, 2.7, 7.7, y + 0.45, a * s, STRAIGHT)
        stream(c, 7.7, 2.7, y - 0.65, b * s, BENT)
        lines(c, 10.4, y + 0.35, ["\\textbf{" + name + "}", more], color=DONE if name == "at rest" else STAR)
        assert name != "at rest" or abs(a - b) < 1e-6


@figure("p9-09-mixture-against-time", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four curves of the share of the bent form against time from 0 to 6 units. Two begin at 0 and rise, two begin at 1 and fall. The solid ones come near to 0.85 after three units, the broken ones for half the lamp need twice as long. All four end at the same level.")
def against_time(c):
    """P9, Chapter 9, fig:ret-time."""
    page(c, FULL, 2.7)
    p = Plot(c, (1.4, 1.35, 9.8, 6.1), (0, 6), (0, 1))
    p.axes((0, 1, 2, 3, 4, 5, 6), (0, 0.2, 0.4, 0.6, 0.8, 1), "time, in units of the first lamp", "share of the bent form")
    p.level(switch.rest(FIRST), color=GREY, width=0.8)
    for start, color in ((0, STRAIGHT), (1, BENT)):
        for strength, dash in ((1, "solid"), (0.5, "dashed")):
            p.curve(np.vectorize(lambda t, k=strength, s=start: switch.share(FIRST, k * t, s)), color=color, width=1.8, dash=dash)
    lines(c, 10.1, 5.85, ["\\textbf{all bent} at first"], color=BENT)
    lines(c, 10.1, 5.2, ["\\textbf{at rest:} 0.85"], color=GREY)
    lines(c, 10.1, 4.0, ["\\textbf{all straight}", "at first"], color=STRAIGHT)
    lines(c, 10.1, 2.5, ["solid: the lamp", "broken: half of it"])


@figure("p9-09-equilibrium-or-standstill", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two closed boxes side by side. Left, an equilibrium: two thin arrows of the same width between two forms, nothing goes in and nothing comes out. Right, a standstill in light: two arrows of the same width, a photon goes in from the left and a wavy arrow of warmth goes out to the right.")
def standstill(c):
    """P9, Chapter 9, fig:ret-standstill."""
    page(c, FULL, 2.7)
    for x, name, color in ((0.3, "an equilibrium", INK), (7.4, "a standstill in light", STAR)):
        card(c, x + 0.6, 1.9, x + 5.0, 5.7, color=color, fill=tint(color, 0.95), width=1.4)
        words(c, x + 2.8, 6.2, "\\textbf{" + name + "}", color=color)
        c.circle((x + 1.35, 3.8), 0.42, color=STRAIGHT, fill=tint(STRAIGHT, 0.7), width=1.2)
        c.circle((x + 4.25, 3.8), 0.42, color=BENT, fill=tint(BENT, 0.7), width=1.2)
        stream(c, x + 1.95, x + 3.65, 4.15, 0.2, STRAIGHT)
        stream(c, x + 3.65, x + 1.95, 3.45, 0.2, BENT)
    words(c, 3.1, 1.25, "nothing goes in, nothing comes out")
    words(c, 3.1, 0.65, "energies set the mixture", color=GREY)
    photon(c, (6.7, 5.0), (8.45, 5.0), 435, 2.0)
    words(c, 7.2, 5.4, "light", color=hue(435))
    wavy(c, (11.8, 2.5), (13.3, 2.5), color=HEAT)
    words(c, 13.02, 2.95, "warmth", color=HEAT)
    words(c, 10.2, 1.25, "it stays only while the lamp shines")
    words(c, 10.2, 0.65, "the colour sets the mixture", color=GREY)


@figure("p9-09-check-compute-the-mixture", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="A card with four numbers of an invented switch. Straight to bent: epsilon 8000, yield 0.30. Bent to straight: epsilon 2000, yield 0.40.")
def compute(c):
    """P9, Chapter 9, fig:ret-check-compute."""
    page(c, FULL, 1.9)
    r = next(r for r in switch.table("switch.csv") if r["switch"] == "check")
    for y, a, b, color, e, f in ((3.4, "straight", "bent", STRAIGHT, r["eps_straight"], r["yield_to_bent"]), (1.4, "bent", "straight", BENT, r["eps_bent"], r["yield_to_straight"])):
        card(c, 0.3, y - 0.75, 13.3, y + 0.75, color=color, fill=tint(color, 0.93), width=1.2)
        words(c, 0.7, y, "\\textbf{" + a + "}", pos="right", color=color)
        c.arrow((2.5, y), (3.7, y), color=color, width=1.8)
        words(c, 4.0, y, "\\textbf{" + b + "}", pos="right", color=color)
        words(c, 6.1, y, f"$\\varepsilon = {e}$ L/(mol cm)", pos="right")
        words(c, 10.9, y, f"$\\Phi = {f}$", pos="right")


@figure("p9-09-problem-three-colours", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three pairs of bars. Colour A: 900 for straight to bent and 300 for bent to straight. Colour B: 2400 and 1600. Colour C: 200 and 20.")
def colours(c):
    """P9, Chapter 9, fig:ret-problem-colours."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.6, 1.2, 9.4, 5.8), (0, 3), (0, 2500))
    p.axes((), (0, 500, 1000, 1500, 2000, 2500), "", "$\\varepsilon\\Phi$, L/(mol cm)")
    for k, (name, a, b) in enumerate((("A", 900, 300), ("B", 2400, 1600), ("C", 200, 20))):
        for s, v, color in ((0.18, a, STRAIGHT), (0.52, b, BENT)):
            (x0, y0), (x1, y1) = p.at(k + s, 0), p.at(k + s + 0.3, v)
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(color, 0.45), color=color, width=1.0)
            words(c, (x0 + x1) / 2, y1 + 0.24, f"{v}")
        words(c, p.at(k + 0.5, 0)[0], 0.75, f"\\textbf{{{name}}}")
    lines(c, 9.9, 5.0, ["\\textbf{first bar:}", "straight to bent"], color=STRAIGHT)
    lines(c, 9.9, 3.3, ["\\textbf{second bar:}", "bent to straight"], color=BENT)


@figure("p9-09-problem-lamp-strength", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Seven open rings that rise from left to right. The strength of the lamp goes from 0.1 to 100 in factors of ten, the share of the bent form from 0.22 at the left end over 0.66 at 1 to 0.85 at the right end, where the rings lie on a level.")
def lamp(c):
    """P9, Chapter 9, fig:ret-problem-lamp."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.6, 1.35, 12.9, 5.8), (-1.2, 2.2), (0, 1))
    p.axes((-1, 0, 1, 2), (0, 0.2, 0.4, 0.6, 0.8, 1), "strength $L$ of the lamp", "share of the bent form at rest", fx=lambda v: f"{10 ** v:g}")
    rows = switch.table("lamp.csv")
    p.dots([math.log10(float(r["strength"])) for r in rows], [float(r["share_bent"]) for r in rows], r=2.6, color=STAR, hollow=True)
