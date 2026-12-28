"""P9, Chapter 6: the grid of the data lab, the pictures of the problems and the picture of the summary."""

from _p9_qch import (
    DONE,
    FULL,
    GLOW,
    GREY,
    INK,
    PALE,
    PART,
    WARM,
    WIDE,
    Plot,
    ball,
    bold,
    card,
    figure,
    math,
    np,
    page,
    part,
    ring,
    rows,
    tint,
    words,
)

COLOURS = "real"


@figure("p9-06-lab-grid", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Empty graph paper. Across, helium from 0 to 9 in steps of 1, in ten to the eighteenth atoms in a cubic centimetre. Up, the value from 0 to 1.2 in steps of 0.1 with a fine line at each 0.02.")
def paper(c):
    """P9, Chapter 6, fig:qch-lab-grid."""
    page(c, FULL, 3.6)
    p = Plot(c, (1.0, 1.25, 13.4, 8.3), (0, 9), (0, 1.2))
    for k in range(61):
        p.level(k / 50, color=PALE if k % 5 else GREY, width=0.35 if k % 5 else 0.6, dash="solid")
    for k in range(46):
        p.upright(k / 5, 0, 1.2, color=PALE if k % 5 else GREY, width=0.35 if k % 5 else 0.6, dash="solid")
    p.axes(range(10), [round(k / 10, 1) for k in range(13)], "helium, 10$^{18}$ atoms in 1 cm$^3$", "value for light of 302 nm")


@figure("p9-06-problem-three-partners", size=(0.95 * FULL, 2.8), aspect="auto", kind="graph",
        alt="Three lines of open rings that begin at 1, for one dye with three partners from 0 to 12 millimoles in a litre. The line for I is the steepest and reaches 3.4 at 4. The line for G goes through 1.6 at 4 and 2.8 at 12. The line for H rises only to 1.36 at 12.")
def partners(c):
    """P9, Chapter 6, fig:qch-problem-partners. Invented: 150, 30 and 600 L/mol."""
    page(c, 0.95 * FULL, 2.8)
    p = Plot(c, (1.1, 1.25, 9.6, 6.2), (0, 12.6), (0, 3.6))
    p.axes(range(0, 13, 2), range(4), "partner, mmol/L", "$F_0/F$")
    for v in range(1, 19):
        p.level(v / 5, color=PALE, width=0.8 if v % 5 == 0 else 0.4, dash="solid")
    for name, k, us, hue in (("G", 0.15, (0, 2, 4, 6, 8, 10, 12), INK), ("H", 0.03, (2, 4, 6, 8, 10, 12), GREY), ("I", 0.6, (1, 2, 3, 4), PART)):
        p.curve(lambda u, k=k: 1 + k * u, 0, us[-1], color=hue, width=1.4)
        for u in us:
            ring(c, *p.at(u, 1 + k * u), color=hue)
        x, y = p.at(us[-1], 1 + k * us[-1])
        words(c, x + 0.35, y, bold(name), pos="right", color=hue)
    words(c, 10.3, 5.8, "the dye lives", pos="right")
    words(c, 10.3, 5.3, "30 ns without", pos="right")
    words(c, 10.3, 4.8, "a partner", pos="right")


@figure("p9-06-problem-unknown-quencher", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Five tubes with a dye and more and more of a partner. Partner 0, 5, 10, 15 and 20 millimoles in a litre. Photons in a second 19820, 15420, 12430, 10430 and 9020. Lifetimes 12.0, 9.1, 7.6, 6.3 and 5.5 nanoseconds.")
def tubes(c):
    """P9, Chapter 6, fig:qch-problem-tubes. The numbers stand in data/P9/quench-model."""
    page(c, FULL, 2.3)
    for y, name in ((1.9, "partner, mmol/L"), (1.25, "photons in 1 s"), (0.6, "lifetime, ns")):
        words(c, 0.1, y, name, pos="right")
    c.segment((0.1, 1.57), (WIDE - 0.1, 1.57), color=PALE, width=0.8)
    c.segment((0.1, 0.92), (WIDE - 0.1, 0.92), color=PALE, width=0.8)
    got = rows("quench-model", "extract", "tubes.csv")
    first = float(got[0]["photons"])
    for k, r in enumerate(got):
        x, n, q = 4.3 + 2.05 * k, float(r["photons"]), int(r["partner_mmol_per_l"])
        c.path([(x - 0.42, 5.4), (x - 0.42, 2.85), (x - 0.25, 2.55), (x + 0.25, 2.55), (x + 0.42, 2.85), (x + 0.42, 5.4)], color=INK, width=1.4)
        c.polygon([(x - 0.4, 4.9), (x - 0.4, 2.86), (x - 0.24, 2.57), (x + 0.24, 2.57), (x + 0.4, 2.86), (x + 0.4, 4.9)], fill=tint(GLOW, 1 - 0.75 * n / first), color=None)
        for j in range(q // 5 * 2):
            part(c, x - 0.2 + 0.4 * (j % 2), 2.95 + 0.42 * (j // 2) + 0.12 * (j % 2), 0.07)
        for y, t in ((1.9, f"{q}"), (1.25, f"{int(n):,}"), (0.6, r["lifetime_ns"])):
            words(c, x, y, t)


@figure("p9-06-problem-three-glasses", size=(0.95 * FULL, 3.0), aspect="auto", kind="graph",
        alt="Four straight lines on a scale of powers of ten, against the time from 0 to 20 nanoseconds. Alone begins at 1000 and falls to 82 at 20 nanoseconds. X begins at 500 and runs beside it. Y begins at 1000 and falls quicker, to 82 at 10 nanoseconds. Z begins at 500 and falls as quickly as Y.")
def glasses(c):
    """P9, Chapter 6, fig:qch-problem-glasses. Invented: heights 1000 and 500, lifetimes 8 and 4 ns."""
    page(c, 0.95 * FULL, 3.0)
    p = Plot(c, (1.3, 1.25, 9.6, 6.7), (0, 20), (1, 3.1))
    p.axes(range(0, 21, 4), (), "time after the flash, ns", "glow, any unit")
    for e in (1, 2, 3):
        for m in range(1, 10):
            v = e + math.log10(m)
            if v <= 3.1:
                p.level(v, color=PALE, width=0.9 if m == 1 else 0.4, dash="solid")
                if m in (1, 2, 5):
                    words(c, 1.15, p.at(0, v)[1], str(m * 10**e), pos="left")
    for name, h, t, hue, dash in (("alone", 1000, 8, GREY, "solid"), ("X", 500, 8, INK, "solid"), ("Y", 1000, 4, PART, "solid"), ("Z", 500, 4, WARM, "dashed")):
        end = min(20.0, t * math.log(h / 10))
        p.curve(lambda u, h=h, t=t: np.log10(h) - u / t / math.log(10), 0, end, color=hue, width=1.6, dash=dash)
        if end == 20:
            words(c, 9.8, p.at(20, math.log10(h) - 20 / t / math.log(10))[1], bold(name), pos="right", color=hue)
        else:
            u = 15.2 if name == "Y" else 10.2
            x, y = p.at(u, math.log10(h) - u / t / math.log(10))
            words(c, x + (0.2 if name == "Y" else -0.2), y + (0.2 if name == "Y" else -0.2), bold(name), pos="right" if name == "Y" else "left", color=hue)


@figure("p9-06-summary-line-rate-judge", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Four fields in a row with arrows between them. One, a rising line: the slope tells how much a partner takes. Two, divide by the lifetime: the rate constant. Three, a scale with a limit: is it slower than the partner can swim? Four, a clock: if the lifetime falls with the glow it is a collision, if it stays it is a pair in the dark.")
def judge(c):
    """P9, Chapter 6, fig:qch-summary."""
    page(c, FULL, 3.3)
    w, g = 2.93, 0.5
    heads = ("the slope", "the lifetime", "the limit", "the clock")
    for k, name in enumerate(heads):
        x = 0.06 + k * (w + g)
        card(c, x, 2.9, x + w, 8.2)
        words(c, x + w / 2, 7.75, bold(f"{k + 1}. {name}"))
        if k < 3:
            c.arrow((x + w + 0.04, 5.5), (x + w + g - 0.04, 5.5), color=INK, width=1.6)
    # 1: the line
    p = Plot(c, (0.55, 4.4, 2.7, 7.0), (0, 10), (0, 3))
    c.arrow((0.55, 4.4), (2.85, 4.4), color=INK, width=1.0)
    c.arrow((0.55, 4.4), (0.55, 7.25), color=INK, width=1.0)
    p.curve(lambda u: 1 + 0.17 * u, color=INK, width=1.6)
    for u in (0, 2.5, 5, 7.5, 10):
        ring(c, *p.at(u, 1 + 0.17 * u), r=0.09)
    words(c, 1.75, 4.1, "partner")
    words(c, 0.06 + w / 2, 3.3, "$F_0/F$ rises by $K_\\mathrm{SV}$")
    # 2: divide
    x = 0.06 + w + g
    words(c, x + w / 2, 5.9, "$k_\\mathrm{q} = \\dfrac{K_\\mathrm{SV}}{\\tau_0}$")
    words(c, x + w / 2, 4.1, "a long life gives")
    words(c, x + w / 2, 3.5, "a steep line too")
    # 3: the scale
    x = 0.06 + 2 * (w + g)
    c.segment((x + 0.3, 5.0), (x + w - 0.3, 5.0), color=INK, width=1.2)
    for k, n in enumerate((9, 10, 11)):
        u = x + 0.45 + 1.05 * k
        c.segment((u, 4.88), (u, 5.12), color=INK, width=1.0)
        words(c, u, 4.55, f"$10^{{{n}}}$")
    u = x + 0.45 + 1.05 * (math.log10(7.4e9) - 9)
    c.polygon([(u, 5.02), (x + w - 0.3, 5.02), (x + w - 0.3, 6.5), (u, 6.5)], fill=tint(GREY, 0.8), color=None)
    c.segment((u, 5.0), (u, 6.9), color=GREY, width=1.2, dash="dashed")
    words(c, x + w / 2, 7.15, "limit in water", color=GREY)
    words(c, (u + x + w - 0.3) / 2, 5.75, "no", color=GREY)
    words(c, x + w / 2, 3.8, "$k_\\mathrm{q}$, L/(mol s)")
    # 4: the clock
    x = 0.06 + 3 * (w + g)
    for y, one, two, hue in ((6.2, "falls too:", "collision", PART), (4.3, "stays:", "pair in the dark", DONE)):
        ball(c, x + 0.42, y, 0.24, excited=y > 5)
        part(c, x + (0.92 if y > 5 else 0.75), y, 0.11)
        words(c, x + 1.15, y + 0.28, one, pos="right")
        words(c, x + 1.15, y - 0.28, two if y > 5 else "dark pair", pos="right", color=hue)
    # the lower row
    for x0, x1, head, text, hue in ((0.06, 6.57, "a line by itself", "tells how much, and not in which way", INK), (6.77, 13.28, "line, lifetime, limit, clock", "together they name the way", DONE)):
        card(c, x0, 0.2, x1, 2.3, color=hue)
        words(c, (x0 + x1) / 2, 1.65, bold(head))
        words(c, (x0 + x1) / 2, 0.85, text)
