"""P9, Chapter 7: drawings of the pair, of the exchange and of the ways to read a ruler. Nothing here is measured, the numbers are asserted."""

from _p9_07 import (
    BACK, FULL, GIVER, GREY, INK, LAMP, MARK, R0, SPIN, TAKER, WRONG, W, arrow, bold, card, cross, distance, electron, figure, giver, grid, heat, level, lines, math, np, page, ray, share, taker, tint, words,
)


def jump(c, p, q, color=INK, width=2.6):
    """The jump of the energy: a thick bent arrow without waves, because nothing flies and nothing gets warm."""
    t = np.linspace(0, 1, 30)
    way = [(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u + 0.45 * math.sin(math.pi * u)) for u in t]
    c.path(way[:-1], color=color, width=width)
    c.path(way[-3:], color=color, width=width, arrow="->")


@figure("p9-07-three-views-a-jump", size=(FULL, 2.8), aspect="auto", kind="story",
        alt="Three panels. What you see: a violet ray goes into a tube, and a blue and an ochre ray come out. What is there: a blue giver and an ochre taker 5 nanometres apart with a bent arrow between them. "
            "What we write: two energy maps side by side. In the giver a wavy arrow goes down, in the taker a wavy arrow goes up, and a bent arrow joins them.")
def views(c):
    """P9, Chapter 7, fig:rul-three-views."""
    page(c, 2.8)
    wide = W / 3
    for k, name in enumerate(("What you see", "What is there", "What we write")):
        card(c, k * wide + 0.08, 0.15, (k + 1) * wide - 0.08, 6.3, GREY, 0.97)
        words(c, (k + 0.5) * wide, 6.7, bold(name))
    c.rounded_rect(1.75, 1.6, 2.75, 5.0, 0.35, fill=tint(TAKER, 0.75), color=INK, width=1.2)
    ray(c, (0.3, 3.3), (1.6, 3.3), LAMP, 2.0)
    words(c, 0.9, 3.75, "lamp", color=LAMP)
    ray(c, (2.85, 3.9), (4.2, 4.35), GIVER, 1.4)
    ray(c, (2.85, 2.8), (4.2, 2.35), TAKER, 2.4)
    words(c, 3.55, 4.75, "blue", color=GIVER)
    words(c, 3.55, 1.95, "yellow", color=TAKER)
    words(c, 2.25, 0.8, "two colours come out")
    x = wide
    giver(c, x + 1.0, 3.2, 0.34)
    taker(c, x + 3.4, 3.2, 0.34)
    jump(c, (x + 1.35, 3.65), (x + 3.0, 3.65))
    words(c, x + 1.0, 2.5, "giver", color=GIVER)
    words(c, x + 3.4, 2.5, "taker", color=TAKER)
    words(c, x + 2.2, 4.6, "the lift")
    words(c, x + 2.2, 0.8, "some nanometres apart")
    x = 2 * wide
    level(c, x + 0.45, x + 1.75, 1.7)
    level(c, x + 0.45, x + 1.75, 4.4, GIVER)
    level(c, x + 2.75, x + 4.05, 1.7)
    level(c, x + 2.75, x + 4.05, 4.1, TAKER)
    heat(c, (x + 1.1, 4.3), (x + 1.1, 1.8), GIVER, 5)
    heat(c, (x + 3.4, 1.8), (x + 3.4, 4.0), TAKER, 5)
    jump(c, (x + 1.35, 3.0), (x + 3.15, 3.0))
    words(c, x + 1.1, 4.8, "$\\mathrm{G}^{*}$", color=GIVER)
    words(c, x + 3.4, 4.5, "$\\mathrm{T}^{*}$", color=TAKER)
    words(c, x + 1.1, 1.3, "G")
    words(c, x + 3.4, 1.3, "T")
    words(c, x + 2.25, 0.8, "one down, one up")


@figure("p9-07-check-is-it-a-jump", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="A table with three flasks. The giver by itself has the brightness 100 and the lifetime 4.0 nanoseconds. Flask A: 60, 4.0 nanoseconds, the second substance glows. Flask B: 60, 2.4 nanoseconds, it glows. Flask C: 60, 2.4 nanoseconds, it does not glow.")
def flasks(c):
    """P9, Chapter 7, fig:rul-check-jump."""
    page(c, 1.75)
    xs, ys = grid(c, 0.15, 4.25, (3.9, 3.0, 3.0, 3.2), (0.95, 0.72, 0.72, 0.72, 0.72), GREY)
    head = ("", "giver, brightness", "giver, lifetime", "second substance")
    rows = (("giver by itself", "100", "4.0 ns", "not there"), ("flask A", "60", "4.0 ns", "glows"), ("flask B", "60", "2.4 ns", "glows"), ("flask C", "60", "2.4 ns", "dark"))
    for y, row in zip(ys, (head, *rows), strict=True):
        for k, text in enumerate(row):
            words(c, xs[k] + (0.1 if k == 0 else 1.5), y, bold(text) if (k == 0 or y == ys[0]) and text else text, "right" if k == 0 else "center", color=TAKER if text == "glows" else INK)


@figure("p9-07-no-photon-between", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Two rows. Above: a photon leaves the giver as a straight arrow and is swallowed by the taker, and the lifetime of the giver stays at 4.0 nanoseconds, marked as not found. "
            "Below: a bent arrow joins giver and taker in one step, and the lifetime of the giver falls to 2.0 nanoseconds, marked as found.")
def nophoton(c):
    """P9, Chapter 7, fig:rul-no-photon."""
    page(c, 2.9)
    for y, good in ((5.45, False), (1.95, True)):
        color = GIVER if good else WRONG
        card(c, 0.1, y - 1.6, W - 0.1, y + 1.6, color, 0.95)
        words(c, 0.35, y + 1.2, bold("One step" if good else "A flying photon"), "right", color=color)
        giver(c, 1.3, y - 0.2, 0.3)
        taker(c, 5.3, y - 0.2, 0.3)
        words(c, 1.3, y - 0.85, "giver", color=GIVER)
        words(c, 5.3, y - 0.85, "taker", color=TAKER)
        if good:
            jump(c, (1.7, y + 0.1), (4.85, y + 0.1))
            words(c, 3.3, y - 0.3, "both change together")
        else:
            ray(c, (1.75, y - 0.2), (4.8, y - 0.2), LAMP, 2.0)
            words(c, 3.3, y + 0.2, "first out, then in")
        words(c, 6.15, y + 0.35, "lifetime of the giver:", "right")
        words(c, 6.15, y - 0.15, ("4.0 ns with, 4.0 ns without", "2.0 ns with, 4.0 ns without")[good], "right")
        words(c, 6.15, y - 0.65, "(for a share of one half)", "right", color=GREY)
        words(c, 11.7, y + 0.1, bold("found") if good else "not found", color=color)
        if not good:
            cross(c, 11.7, y - 0.55, 0.18)


@figure("p9-07-two-small-antennas", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="The giver stands at the left with an arrow for its dipole and curved field lines around it that are thick near it and thin farther away. The taker stands in the field with its own arrow. Under the picture a bar of 5 nanometres is compared with a wave of 500 nanometres, which would be one hundred times as long.")
def antennas(c):
    """P9, Chapter 7, fig:rul-antennas. The curves are field lines of a dipole, r = L sin(theta)^2."""
    page(c, 2.7)
    x0, y0 = 4.2, 3.9
    th = np.linspace(0.02, math.pi - 0.02, 160)
    for length, width, k in ((1.5, 1.7, 0.0), (2.6, 1.2, 0.25), (4.0, 0.9, 0.45), (6.0, 0.6, 0.62)):
        for side in (1, -1):
            r = length * np.sin(th) ** 2
            pts = [(x0 + side * a * math.sin(b), y0 + a * math.cos(b)) for a, b in zip(r, th, strict=True)]
            run = []
            for p in pts:
                if 0.1 < p[0] < W - 0.1 and 1.75 < p[1] < 6.65:
                    run.append(p)
                elif len(run) > 1:
                    c.path(run, color=tint(GIVER, k), width=width, layer=BACK)
                    run = []
                else:
                    run = []
            if len(run) > 1:
                c.path(run, color=tint(GIVER, k), width=width, layer=BACK)
    giver(c, x0, y0, 0.34, lit=False)
    arrow(c, (x0, y0 - 0.62), (x0, y0 + 0.62), GIVER, 2.6, layer=MARK)
    taker(c, 8.5, y0, 0.34, lit=False)
    arrow(c, (8.5, y0 + 0.62), (8.5, y0 - 0.62), TAKER, 2.6, layer=MARK)
    words(c, x0 - 0.5, y0, bold("giver"), "left", color=GIVER)
    words(c, 9.1, y0 + 0.25, bold("taker"), "right", color=TAKER)
    words(c, 9.1, y0 - 0.25, "swings in the field", "right", color=TAKER)
    c.segment((x0, 1.35), (8.5, 1.35), color=INK, width=0.9)
    for u in (x0, 8.5):
        c.segment((u, 1.22), (u, 1.48), color=INK, width=0.9)
    words(c, 6.35, 0.98, "5 nm")
    assert abs((8.5 - x0) / 5 * 480 / 100 - 4.1) < 0.05
    words(c, W / 2, 0.38, "A wave of blue light, 480 nm long, would reach over 4 metres on this scale.", color=GREY)


@figure("p9-07-arrows-and-directions", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="Three pairs of arrows at one distance. In the first both arrows point along the line that joins them, and kappa squared is 4. In the second both stand across the line and side by side, and it is 1. In the third the first arrow lies along the line and the second one stands across it, and it is 0.")
def arrows(c):
    """P9, Chapter 7, fig:rul-arrows. The moving form is interactive/arrows-and-directions."""
    page(c, 2.0)
    for k, (a, b, want, name) in enumerate(((0, 0, 4, "in one line"), (90, 90, 1, "side by side"), (0, 90, 0, "one across"))):
        kappa = math.sin(math.radians(a)) * math.sin(math.radians(b)) - 2 * math.cos(math.radians(a)) * math.cos(math.radians(b))
        assert abs(kappa**2 - want) < 1e-9
        x = 1.3 + 4.5 * k
        c.segment((x, 3.0), (x + 2.1, 3.0), color=GREY, width=0.8, dash="dashed")
        for u, ang, color in ((x, a, GIVER), (x + 2.1, b, TAKER)):
            d = (0.62 * math.cos(math.radians(ang)), 0.62 * math.sin(math.radians(ang)))
            arrow(c, (u - d[0], 3.0 - d[1]), (u + d[0], 3.0 + d[1]), color, 3.0)
        words(c, x + 1.05, 4.5, name)
        words(c, x + 1.05, 1.6, bold(f"$\\kappa^2$ = {want}"))
        words(c, x + 1.05, 1.05, ("strongest", "medium", "no jump")[k], color=GREY)


@figure("p9-07-check-one-laboratory-alone", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Four cards. A, laboratory 1: the share is 0.42 plus or minus 0.03. B, laboratory 2: the share is 0.46 plus or minus 0.03. C, laboratory 1: the distance is 6.3 plus or minus 0.1 nanometres. D, laboratory 1: after the binding the distance is 1.06 times as long as before.")
def one(c):
    """P9, Chapter 7, fig:rul-check-one-laboratory."""
    page(c, 2.5)
    assert abs(distance(0.42, 6.0) - 6.3) < 0.04
    cards = (("A", "Laboratory 1", "The share is 0.42 ± 0.03."), ("B", "Laboratory 2", "The share is 0.46 ± 0.03."), ("C", "Laboratory 1", "The distance is 6.3 ± 0.1 nm."), ("D", "Laboratory 1", "After the binding the distance is"))
    for k, (name, who, text) in enumerate(cards):
        x, y = 0.15 + (k % 2) * 6.65, 3.3 - (k // 2) * 3.05
        card(c, x, y, x + 6.4, y + 2.75, TAKER if k % 2 else GIVER, 0.94)
        words(c, x + 0.3, y + 2.25, bold(name), "right", color=TAKER if k % 2 else GIVER)
        words(c, x + 0.9, y + 2.25, who, "right", color=GREY)
        words(c, x + 0.3, y + (1.15 if k < 3 else 1.35), text, "right")
        if k == 3:
            words(c, x + 0.3, y + 0.85, "1.06 times as long as before.", "right")


def molecule(c, x, y, low, high, color, name, star=False):
    """Two orbitals of a molecule with their electrons. low and high: lists of True (spin up) and False (spin down)."""
    for v, spins in ((y, low), (y + 1.9, high)):
        level(c, x - 0.62, x + 0.62, v, color)
        for k, up in enumerate(spins):
            electron(c, x + (0 if len(spins) == 1 else 0.25 * (2 * k - 1)), v, up)
    words(c, x, y - 0.75, bold(name + ("$^{*}$" if star else "")), color=color)


@figure("p9-07-electrons-change-places", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Before: the giver has one electron in its lower orbital and one in its upper orbital, the taker has two in the lower one. An arrow leads the upper electron of the giver to the upper orbital of the taker, another one leads a lower electron of the taker to the lower orbital of the giver. "
            "After: the giver has two electrons in the lower orbital, and the taker has one below and one above.")
def electrons(c):
    """P9, Chapter 7, fig:rul-electrons."""
    page(c, 2.6)
    for x, name in ((0.1, "before"), (7.35, "after")):
        card(c, x, 0.2, x + 6.0, 6.35, GREY, 0.97)
        words(c, x + 0.25, 5.95, bold(name), "right", color=GREY)
    molecule(c, 1.4, 2.0, [True], [False], GIVER, "giver", True)
    molecule(c, 4.8, 2.0, [True, False], [], TAKER, "taker")
    molecule(c, 8.65, 2.0, [True, False], [], GIVER, "giver")
    molecule(c, 12.05, 2.0, [True], [False], TAKER, "taker", True)
    t = np.linspace(0, 1, 30)
    for p, q, h, color in (((2.1, 4.1), (4.05, 4.1), 0.5, GIVER), ((4.05, 1.8), (2.1, 1.8), -0.5, TAKER)):
        way = [(p[0] + (q[0] - p[0]) * u, p[1] + h * math.sin(math.pi * u)) for u in t]
        c.path(way, color=color, width=1.8, arrow="->")
    words(c, 3.1, 4.95, "one goes over")
    words(c, 3.1, 0.92, "one comes back")
    arrow(c, (6.3, 3.3), (7.2, 3.3), INK, 2.2)


@figure("p9-07-triplets-need-a-touch", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Above: a giver in its triplet with two electrons of the same spin and a taker with a pair. Beside them the state after the exchange: the giver has a pair, and the taker has two electrons of the same spin. No arrow has turned. Below: for the way of Förster the giver and the taker would each have to turn a spin, and this is crossed out.")
def triplets(c):
    """P9, Chapter 7, fig:rul-triplets."""
    page(c, 3.1)
    card(c, 0.1, 2.05, W - 0.1, 7.7, SPIN, 0.96)
    words(c, 0.35, 7.3, bold("By exchange"), "right", color=SPIN)
    molecule(c, 1.4, 3.5, [True], [True], GIVER, "triplet")
    molecule(c, 4.3, 3.5, [True, False], [], TAKER, "singlet")
    molecule(c, 9.1, 3.5, [True, False], [], GIVER, "singlet")
    molecule(c, 12.0, 3.5, [True], [True], TAKER, "triplet")
    arrow(c, (2.1, 5.5), (3.55, 5.5), GIVER, 1.8)
    arrow(c, (3.55, 3.4), (2.1, 3.4), TAKER, 1.8)
    arrow(c, (6.0, 4.3), (7.4, 4.3), INK, 2.2)
    words(c, 6.7, 4.75, "no spin turns")
    for x in (2.85, 10.55):
        words(c, x, 6.65, "three up, one down", color=GREY)
    card(c, 0.1, 0.15, W - 0.1, 1.85, WRONG, 0.95)
    words(c, 0.35, 1.4, bold("By the field of a dipole"), "right", color=WRONG)
    words(c, 0.35, 0.7, "The giver would have to turn a spin, and the taker too.", "right")
    cross(c, 12.5, 1.0, 0.25)


@figure("p9-07-error-a-flying-photon", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Left, crossed out: a photon as a straight arrow flies from the giver to the taker. Under it stands: 9 of 100,000 would hit at 5.85 nanometres. Right: the bent arrow of the jump. Under it stands: 50 of 100 arrive, and the giver gets twice as fast.")
def error(c):
    """P9, Chapter 7, fig:rul-error-photon. The share of a sphere that one band can catch: 0.040 nm^2 of 4 pi (5.85 nm)^2."""
    page(c, 2.6)
    assert abs(0.040 / (4 * math.pi * R0**2) * 1e5 - 9.3) < 0.1 and float(share(R0, R0)) == 0.5
    for x, good in ((0.1, False), (6.85, True)):
        color = GIVER if good else WRONG
        card(c, x, 0.2, x + 6.5, 6.4, color, 0.95)
        words(c, x + 0.3, 5.95, bold("the jump" if good else "drawn often, but wrong"), "right", color=color)
        giver(c, x + 1.2, 3.7, 0.34)
        taker(c, x + 5.2, 3.7, 0.34)
        if good:
            jump(c, (x + 1.65, 4.05), (x + 4.7, 4.05))
        else:
            ray(c, (x + 1.7, 3.7), (x + 4.65, 3.7), LAMP, 2.2)
            cross(c, x + 3.2, 3.7, 0.4, width=2.4)
        lines(c, x + 3.25, 2.4, (("50 of 100 arrive.", "The giver gets twice as fast.") if good else ("Only 9 of 100,000 would hit.", "The giver would live as before.")), step=0.55)
        words(c, x + 3.25, 0.75, "at 5.85 nm", color=GREY)


@figure("p9-07-summary-a-ruler-of-light", size=(FULL, 3.3), aspect="auto", kind="story",
        alt="A map of the ruler. Four cards on the left, the overlap, the arrows, the liquid and the yield, lead to a card with the Förster distance. A card with the measured share lies under it. Both lead to a card with the distance and its two doubts.")
def summary(c):
    """P9, Chapter 7, fig:rul-summary."""
    page(c, 3.3)
    for k, (name, sign) in enumerate((("overlap of two spectra", "$J_{\\mathrm{ov}}$"), ("directions of two arrows", "$\\kappa^2$"), ("liquid between them", "$n$"), ("yield of the giver", "$\\Phi_{\\mathrm{f}}$"))):
        y = 7.55 - 0.98 * k
        card(c, 0.1, y - 0.4, 5.3, y + 0.4, GIVER, 0.93)
        words(c, 0.3, y, name, "right")
        words(c, 5.1, y, sign, "left", color=GIVER)
        c.segment((5.3, y), (5.8, 6.08), color=GREY, width=0.9)
    arrow(c, (5.8, 6.08), (6.45, 6.08), GREY)
    card(c, 6.5, 5.2, 9.2, 6.95, GIVER, 0.85)
    words(c, 7.85, 6.45, bold("the mark"))
    words(c, 7.85, 5.75, "$R_0$", color=GIVER)
    for k, text in enumerate(("glow of the giver falls", "taker shines", "giver gets quicker")):
        y = 2.95 - 0.98 * k
        card(c, 0.1, y - 0.4, 5.3, y + 0.4, TAKER, 0.93)
        words(c, 0.3, y, text, "right")
        c.segment((5.3, y), (5.8, 1.97), color=GREY, width=0.9)
    arrow(c, (5.8, 1.97), (6.45, 1.97), GREY)
    card(c, 6.5, 1.1, 9.2, 2.85, TAKER, 0.85)
    words(c, 7.85, 2.35, bold("the share"))
    words(c, 7.85, 1.65, "$\\Phi_{\\mathrm{T}}$", color=TAKER)
    arrow(c, (9.2, 5.6), (10.05, 4.75), INK, 1.8)
    arrow(c, (9.2, 2.4), (10.05, 3.25), INK, 1.8)
    card(c, 10.1, 3.0, W - 0.1, 5.0, INK, 0.92)
    words(c, 11.73, 4.45, bold("the distance"))
    words(c, 11.73, 3.65, "$r = R_0(1/\\Phi_{\\mathrm{T}}-1)^{1/6}$")
    words(c, 11.73, 5.75, "7 percent of doubt", color=GIVER)
    words(c, 11.73, 5.3, "from the mark", color=GIVER)
    words(c, 11.73, 2.65, "3 percent or more", color=TAKER)
    words(c, 11.73, 2.2, "from the share", color=TAKER)
