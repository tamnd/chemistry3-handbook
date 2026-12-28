"""P9, Chapter 8: the figures of the fourth and fifth section about electrons, the summary and two problems. On every scale of volts the more negative potential stands above."""

from _p9_nap import (
    ACID,
    BACK,
    BAD,
    BASE,
    ELECTRON,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIGHT,
    STAR,
    F,
    K,
    Plot,
    Volts,
    W,
    ball,
    bold,
    card,
    corner,
    cycle,
    dot,
    figure,
    light,
    math,
    np,
    page,
    power,
    rows,
    signed,
    star,
    tint,
    wavy,
    words,
)

COLOURS = "real"
GIVE, TAKE = ELECTRON, ACID              # gives an electron, takes one


def shell(c, x, y, r=0.17):
    """An electron."""
    c.circle((x, y), r, fill=tint(ELECTRON, 0.35), color=ELECTRON, width=1.0)
    words(c, x, y, "e", size=FINE)


@figure("p9-08-boxes-that-changed", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two pairs of levels. In the dark both electrons are on the lower level and the upper one is empty. After the photon one electron is on the upper level and one on the lower. An arrow leads away from the upper level: gives. An arrow leads into the gap on the lower level: takes.")
def boxes(c):
    """P9, Chapter 8, fig:nap-boxes."""
    page(c, FULL, 2.5)
    low, high = 1.6, 4.4
    words(c, 2.6, 6.0, bold("in the dark"))
    words(c, 9.0, 6.0, bold("excited"), color=STAR)
    star(c, 10.1, 6.05, 0.2)
    for x in (2.6, 9.0):
        c.segment((x - 0.8, low), (x + 0.8, low), color=INK, width=2.4)
        c.segment((x - 0.8, high), (x + 0.8, high), color=INK, width=2.4)
    for x, y in ((2.3, low), (2.9, low), (8.7, low), (8.7, high)):
        shell(c, x, y + 0.24)
    c.circle((9.3, low + 0.24), 0.17, fill="white", color=ELECTRON, width=1.0, dash="dashed")
    light(c, (4.6, 3.0), (6.6, 3.0), color=LIGHT)
    words(c, 5.55, 3.4, "a photon", color=LIGHT)
    words(c, 2.6, 4.95, "empty", color=GREY)
    words(c, 2.6, 0.95, "full", color=GREY)
    words(c, 9.35, 0.95, "a gap", color=GREY)
    c.arrow((9.0, high + 0.24), (11.2, high + 0.24), color=GIVE, width=1.8)
    words(c, 11.35, high + 0.24, bold("gives easily"), pos="right", color=GIVE)
    c.arrow((11.2, low + 0.24), (9.55, low + 0.24), color=TAKE, width=1.8)
    words(c, 11.35, low + 0.24, bold("takes easily"), pos="right", color=TAKE)


LOAN = 2.00
assert round(K / 620 / F, 2) == LOAN


def dye(c, s, v_give, v_take, loan, x, names=True, wide=1.6):
    """The four potentials of a dye: the dark ones at x, the excited ones beside them. Gives the two excited values."""
    up, down = v_give - loan, v_take + loan
    a, b = x + wide + 1.5, x + 2 * wide + 1.5
    s.level(v_give, x, x + wide, color=GREY)
    s.level(v_take, x, x + wide, color=GREY)
    s.level(up, a, b, color=GIVE)
    s.level(down, a, b, color=TAKE)
    return up, down, a, b


@figure("p9-08-better-giver-better-taker", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A scale of volts with the negative values above. The dark dye has minus 1.20 and plus 1.10. The excited dye has minus 0.90 as a giver, above, and plus 0.80 as a taker, below. An arrow of 2.00 volts goes from plus 1.10 up to minus 0.90, and one from minus 1.20 down to plus 0.80.")
def better(c):
    """P9, Chapter 8, fig:nap-better."""
    page(c, FULL, 2.9)
    s = Volts(c, 1.5, 0.5, 6.4, -1.5, 1.5)
    s.axis((-1.5, -1, -0.5, 0, 0.5, 1, 1.5))
    up, down, a, b = dye(c, s, 1.10, -1.20, LOAN, 3.6)
    assert (round(up, 2), round(down, 2)) == (-0.90, 0.80)
    words(c, 4.4, 7.0, bold("dark"), color=GREY)
    words(c, 7.5, 7.0, bold("excited"), color=STAR)
    star(c, 8.55, 7.05, 0.18)
    words(c, 3.45, s.y(1.10), signed(1.10), pos="left", color=GREY)
    words(c, 3.45, s.y(-1.20), signed(-1.20), pos="left", color=GREY)
    words(c, 4.4, s.y(1.10) - 0.33, "gives badly", color=GREY)
    words(c, 4.4, s.y(-1.20) + 0.33, "takes badly", color=GREY)
    words(c, b + 0.2, s.y(up), signed(up) + "   " + bold("gives well"), pos="right", color=GIVE)
    words(c, b + 0.2, s.y(down), signed(down) + "   " + bold("takes well"), pos="right", color=TAKE)
    c.arrow((5.3, s.y(1.10) + 0.05), (a - 0.1, s.y(up) - 0.05), color=LIGHT, width=1.8)
    c.arrow((5.3, s.y(-1.20) - 0.05), (a - 0.1, s.y(down) + 0.05), color=LIGHT, width=1.8)
    words(c, 6.85, s.y(0.0), "2.00 V each", pos="right", color=LIGHT)


@figure("p9-08-who-can-give-to-whom", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A scale of volts with the negative values above. The excited dye gives from minus 0.90 and takes at plus 0.80. A partner Q at minus 0.40 lies below the giver, and an arrow leads to it: the jump gives 0.50 volt. A partner D at plus 0.30 lies above the taker, and an arrow leads from it into the dye: 0.50 volt.")
def who(c):
    """P9, Chapter 8, fig:nap-who."""
    page(c, FULL, 2.8)
    s = Volts(c, 1.5, 0.5, 6.1, -1.5, 1.5)
    s.axis((-1.5, -1, -0.5, 0, 0.5, 1, 1.5))
    up, down, q, d = -0.90, 0.80, -0.40, 0.30
    assert math.isclose(q - up, 0.50) and math.isclose(down - d, 0.50)
    s.level(up, 5.0, 7.0, color=GIVE)
    s.level(down, 5.0, 7.0, color=TAKE)
    words(c, 6.0, 6.7, bold("the excited dye"), color=STAR)
    words(c, 6.0, s.y(up) + 0.33, "(M$^+$/M*) " + signed(up), color=GIVE)
    words(c, 6.0, s.y(down) - 0.35, "(M*/M$^-$) " + signed(down), color=TAKE)
    s.level(q, 9.6, 11.4, color=INK)
    words(c, 11.55, s.y(q), "(Q/Q$^-$)", pos="right")
    words(c, 11.55, s.y(q) - 0.45, signed(q), pos="right")
    c.arrow((7.1, s.y(up) - 0.03), (9.5, s.y(q) + 0.05), color=GIVE, width=1.8)
    words(c, 8.5, s.y(up) - 0.1, "e$^-$, 0.50 V down", pos="right", color=GIVE)
    s.level(d, 2.2, 3.9, color=INK)
    words(c, 3.05, s.y(d) + 0.33, "(D$^+$/D) " + signed(d))
    c.arrow((4.0, s.y(d) - 0.03), (4.95, s.y(down) + 0.05), color=TAKE, width=1.8)
    words(c, 4.0, s.y(down) - 0.05, "e$^-$, 0.50 V down", pos="left", color=TAKE)
    words(c, 9.4, 0.75, "an electron falls downward", pos="right", color=GREY)


@figure("p9-08-check-can-it-jump", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A scale of volts with the negative values above. The dye: dark taker minus 1.4, excited giver minus 1.1, excited taker plus 0.9, dark giver plus 1.2. The partners: X with Q over Q minus at minus 1.5, Y with Q over Q minus at minus 0.7, Z with D plus over D at plus 0.5.")
def jump(c):
    """P9, Chapter 8, fig:nap-check-jump. Invented; the light lends 2.3 V."""
    assert math.isclose(1.2 - 2.3, -1.1) and math.isclose(-1.4 + 2.3, 0.9)
    page(c, FULL, 2.8)
    s = Volts(c, 1.5, 0.4, 6.0, -1.75, 1.5)
    s.axis((-1.5, -1, -0.5, 0, 0.5, 1, 1.5))
    words(c, 4.6, 6.6, bold("the dye"))
    words(c, 11.0, 6.6, bold("the partners"))
    for v, name, color in ((-1.4, "dark, (M/M$^-$)", GREY), (-1.1, "excited, (M$^+$/M*)", GIVE), (0.9, "excited, (M*/M$^-$)", TAKE), (1.2, "dark, (M$^+$/M)", GREY)):
        s.level(v, 2.6, 4.4, color=color)
        words(c, 4.6, s.y(v), name + "  " + signed(v, 1), pos="right", color=color)
    for v, name in ((-1.5, "(Q/Q$^-$)"), (-0.7, "(Q/Q$^-$)"), (0.5, "(D$^+$/D)")):
        s.level(v, 9.0, 10.4, color=INK)
        words(c, 10.6, s.y(v), name + "  " + signed(v, 1), pos="right")


def blade(c, x, y, angle, filled=False, s=0.5, r=1.75):
    """One bipyridine at the metal (x, y): two rings in one plane with a bond between them, and a nitrogen of each ring at the metal."""
    ux, uy = math.cos(angle), math.sin(angle)

    def at(u, v):
        return (x + u * ux - v * uy, y + u * uy + v * ux)

    fill = tint(ELECTRON, 0.55) if filled else tint(GREY, 0.82)
    for side in (1, -1):
        rim = [(r + s * math.sin(k * math.pi / 3), side * (1.5 * s + s * math.cos(k * math.pi / 3))) for k in range(6)]
        n = (r - s * math.sin(math.pi / 3), side * s)
        assert min(math.hypot(n[0] - u, n[1] - v) for u, v in rim) < 1e-9
        c.polygon([at(*p) for p in rim], fill=fill, color=INK, width=1.3, layer=FILL)
        c.segment((x, y), at(*n), color=INK, width=1.1, layer=BACK)
        c.circle(at(*n), 0.15, fill="white", color=None, width=0)
        words(c, *at(*n), "N", size=FINE)
    c.segment(at(r, 0.5 * s), at(r, -0.5 * s), color=INK, width=1.3)


@figure("p9-08-from-metal-to-ring", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Two drawings of the ruthenium ion with its three flat ring molecules around the metal. On the left the metal is Ru 2 plus and the rings are grey. On the right, after blue light, the metal is Ru 3 plus with a gap, and one of the three rings is orange and carries an electron.")
def metal(c):
    """P9, Chapter 8, fig:nap-metal-to-ring."""
    page(c, FULL, 2.7)
    angles = [math.pi / 2, math.pi / 2 + 2 * math.pi / 3, math.pi / 2 - 2 * math.pi / 3]
    y = 3.05
    for x, after in ((2.75, False), (9.6, True)):
        for k, a in enumerate(angles):
            blade(c, x, y, a, filled=after and k == 2)
        c.circle((x, y), 0.52, fill=tint(TAKE, 0.8) if after else tint(GREY, 0.6), color=TAKE if after else INK, width=1.3)
        words(c, x, y, "Ru$^{3+}$" if after else "Ru$^{2+}$")
        words(c, x, 6.4, bold("excited" if after else "in the dark"), color=STAR if after else INK)
    star(c, 10.65, 6.42, 0.18)
    light(c, (5.2, 3.05), (7.1, 3.05), color=LIGHT)
    words(c, 6.1, 3.45, "452 nm", color=LIGHT)
    shell(c, 11.85, 1.75)
    words(c, 11.2, 4.45, "the electron,", pos="right", color=GIVE)
    words(c, 11.2, 4.0, "outside", pos="right", color=GIVE)
    words(c, 9.6, 0.5, "a gap inside, on the metal", color=TAKE)
    words(c, 2.75, 0.5, "three molecules of bpy", color=GREY)


RU = {r["pair"]: float(r["volts"]) for r in rows("partners-of-ruthenium", "extract", "potentials.csv")}
R3, R3S, R2S, R2 = RU["Ru3+/Ru2+"], RU["Ru3+/Ru2+*"], RU["Ru2+*/Ru+"], RU["Ru2+/Ru+"]
assert (R3, R3S, R2S, R2) == (1.29, -0.81, 0.77, -1.33) and round(R3 - R3S, 2) == round(R2S - R2, 2) == 2.10


def three(c, frame, left, right, up, names=("M$^+$", "M", "M$^-$", "M*"), loan=None, wide=1.5):
    """The square of an electron: M* at the top in the middle, below it M, M+ on the left and M- on the right. left = (dark, excited), right = (dark, excited)."""
    x0, y0, x1, y1 = frame
    xm = (x0 + x1) / 2
    corner(c, x0, (y0 + y1) / 2, names[0], w=wide)
    corner(c, x1, (y0 + y1) / 2, names[2], w=wide)
    corner(c, xm, y0, names[1], w=wide)
    corner(c, xm, y1, names[3], excited=True, w=wide)
    light(c, (xm, y0 + 0.42), (xm, y1 - 0.42), color=LIGHT)
    if loan:
        words(c, xm + 0.18, (y0 + y1) / 2, loan, pos="right", color=LIGHT if loan != "?" else BAD)
    mid = (y0 + y1) / 2
    h, d = 0.42, wide / 2 + 0.12

    def tag(p, q, s, color, side, above):
        c.arrow(p, q, color=color, width=1.7)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        lost = s == "?"
        words(c, m[0] + side * 0.25, m[1] + (0.32 if above else -0.32), bold("?") if lost else s, pos="right" if side > 0 else "left", color=BAD if lost else color, **({"size": "Large"} if lost else {}))

    tag((xm - d, y1 - 0.1), (x0 + 0.2, mid + h), left[1], GIVE, -1, True)
    tag((xm - d, y0 + 0.1), (x0 + 0.2, mid - h), left[0], GREY, -1, False)
    tag((xm + d, y1 - 0.1), (x1 - 0.2, mid + h), right[1], TAKE, 1, True)
    tag((xm + d, y0 + 0.1), (x1 - 0.2, mid - h), right[0], GREY, 1, False)


@figure("p9-08-square-of-ruthenium", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="The ion Ru 2 plus below and its excited form above, with an arrow of light of 2.10 volts. To the left arrows lead to Ru 3 plus, with minus 0.81 volt from the excited ion and plus 1.29 from the dark one. To the right arrows lead to Ru plus, with plus 0.77 for the excited ion and minus 1.33 for the dark one.")
def ruthenium(c):
    """P9, Chapter 8, fig:nap-ruthenium."""
    page(c, FULL, 2.7)
    three(c, (2.4, 0.9, 11.06, 5.7), (signed(R3), signed(R3S)), (signed(R2), signed(R2S)), None, names=("Ru$^{3+}$", "Ru$^{2+}$", "Ru$^+$", "Ru$^{2+}$*"), loan="2.10 V")
    words(c, 0.15, 6.3, bold("gives an electron"), pos="right", color=GIVE)
    words(c, W - 0.15, 6.3, bold("takes an electron"), pos="left", color=TAKE)
    words(c, 0.15, 0.4, "volts against the calomel electrode", pos="right", color=GREY, size=FINE)


@figure("p9-08-reach-of-an-electron", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The rate constant of eight partners on a scale of powers of ten from 5 to 11 against the jump in volts from minus 0.4 to plus 0.4. On the right the measured dots lie near ten to the ten, below a dashed line for the meetings. To the left of zero they fall, to 2.2 times ten to the five at minus 0.34 volt.")
def reach(c):
    """P9, Chapter 8, fig:nap-reach. Measured by Bock and others, 1979."""
    page(c, FULL, 2.8)
    p = Plot(c, (1.5, 1.15, 12.9, 6.2), (-0.4, 0.4), (5, 11))
    p.axes(xticks=(-0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4), yticks=range(5, 12), xlabel="jump, V", ylabel="$k_\\mathrm{q}$, L/(mol s)", fy=lambda n: power(int(n)))
    data = [(float(r["volts"]) - R3S, float(r["kq"])) for r in rows("partners-of-ruthenium", "extract", "eight-partners.csv")]
    assert len(data) == 8 and round(data[0][0], 2) == 0.29 and round(data[-1][0], 2) == -0.34
    assert 6500 < next(k for x, k in data if round(x, 2) == -0.09) / data[-1][1] < 7500
    p.room(-0.4, 0, color=GREY, k=0.93)
    p.level(np.log10(2.1e10), color=TAKE)
    p.upright(0)
    p.dots([x for x, _ in data], [np.log10(k) for _, k in data], r=2.6, color=INK)
    p.text(-0.39, 10.62, "the meetings, $2.1 \\times 10^{10}$", color=TAKE, pos="right")
    p.text(-0.38, 9.3, "uphill", color=GREY, pos="right")
    p.text(0.38, 9.3, "downhill", color=GREY, pos="left")
    p.text(0.38, 5.4, "measured", color=GREY, pos="left")


@figure("p9-08-the-way-back", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A scale of volts with the negative values above. Light lifts the electron from plus 1.29 to minus 0.81. The jump to the partner at minus 0.52 spends 0.29 volt. The way back from minus 0.52 to plus 1.29 loses 1.81 volts. Together they are 2.10 volts.")
def back(c):
    """P9, Chapter 8, fig:nap-way-back."""
    page(c, FULL, 2.7)
    q = float(rows("partners-of-ruthenium", "extract", "eight-partners.csv")[0]["volts"])
    assert q == -0.52 and round(q - R3S, 2) == 0.29 and round(R3 - q, 2) == 1.81 and round(q - R3S + R3 - q, 2) == 2.10
    s = Volts(c, 1.5, 0.5, 5.9, -1.2, 1.6)
    s.axis((-1, -0.5, 0, 0.5, 1, 1.5))
    s.level(R3, 2.6, 6.2, color=INK)
    s.level(R3S, 2.6, 5.0, color=GIVE)
    s.level(q, 7.6, 10.2, color=INK)
    light(c, (3.4, s.y(R3) + 0.04), (3.4, s.y(R3S) - 0.04), color=LIGHT)
    words(c, 3.6, s.y(0.3), "light, 2.10 V", pos="right", color=LIGHT)
    words(c, 3.8, s.y(R3S) + 0.33, "excited ion " + signed(R3S), color=GIVE)
    words(c, 4.4, s.y(R3) - 0.35, "(Ru$^{3+}$/Ru$^{2+}$) " + signed(R3))
    words(c, 10.35, s.y(q), "partner " + signed(q), pos="right")
    c.arrow((5.1, s.y(R3S) - 0.02), (7.5, s.y(q) + 0.04), color=GIVE, width=1.8)
    words(c, 5.9, s.y(R3S) + 0.12, "forward, 0.29 V", pos="right", color=GIVE)
    wavy(c, (8.6, s.y(q) - 0.06), (6.3, s.y(R3) + 0.02), turns=8)
    words(c, 8.0, s.y(0.55), "the way back, 1.81 V lost", pos="right", color=GREY)
    words(c, 8.0, s.y(0.55) - 0.5, "if nobody parts the two", pos="right", color=GREY)


@figure("p9-08-check-read-the-square", size=(0.9 * FULL, 2.5), aspect="auto", kind="drawing",
        alt="The square of an invented complex. From the excited M to M plus minus 1.40 volt, from the dark M to M plus plus 0.95. From the excited M to M minus plus 0.60. For the dark M to M minus there is a question mark.")
def check_square(c):
    """P9, Chapter 8, fig:nap-check-complex. Invented; the light lends 2.35 V, and the answer is 0.60 - 2.35 = -1.75."""
    assert math.isclose(0.95 + 1.40, 2.35) and math.isclose(0.60 - 2.35, -1.75)
    page(c, 0.9 * FULL, 2.5)
    three(c, (1.9, 0.8, 10.2, 5.4), (signed(0.95), signed(-1.40)), ("?", signed(0.60)), None, loan=None)
    words(c, 0.1, 5.9, "volts", pos="right", color=GREY)


@figure("p9-08-summary-a-new-substance", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="In the middle an excited molecule with a star. Three arrows lead away from it or to it: a proton leaves, an electron leaves, an electron comes in. Below stands a clock line: all of it must happen before the light comes out.")
def summary(c):
    """P9, Chapter 8, fig:nap-summary."""
    page(c, FULL, 2.6)
    x, y = W / 2, 3.7
    ball(c, x, y, 0.75, excited=True)
    for (x0, y0, x1, y1), name, sub, color, inward in (
        ((0.1, 2.75, 3.9, 4.65), "a stronger acid", "a proton goes", BASE, False),
        ((8.2, 4.0, W - 0.1, 5.9), "a better giver", "an electron goes", GIVE, False),
        ((8.2, 1.65, W - 0.1, 3.55), "a better taker", "an electron comes", TAKE, True),
    ):
        card(c, x0, y0, x1, y1, color=color)
        m = (x0 + x1) / 2
        words(c, m, (y0 + y1) / 2 + 0.28, bold(name), color=color)
        words(c, m, (y0 + y1) / 2 - 0.3, sub)
        p, q = ((x - 0.85, y), (x0 + (x1 - x0) + 0.08, y)) if x1 < x else ((x + 0.75, y + (0.4 if y0 > 3 else -0.4)), (x0 - 0.08, (y0 + y1) / 2))
        c.arrow(q if inward else p, p if inward else q, color=color, width=2.0)
    light(c, (5.2, 5.9), (6.3, 4.55), color=LIGHT)
    words(c, 5.1, 6.05, "one photon", pos="left", color=LIGHT)
    c.arrow((0.4, 0.95), (W - 0.4, 0.95), color="muted", width=1.2)
    dot(c, 0.4, 0.95, INK, 0.11)
    words(c, 0.4, 0.45, "the light goes in", pos="right", color=GREY)
    words(c, W / 2, 1.3, "one clock for all three")
    words(c, W - 0.4, 0.45, "the light has gone out", pos="left", color=GREY)


@figure("p9-08-problem-missing-corners", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Square A in kilojoules per mole: HA, its base and their excited forms, with 46 at the bottom, 330 at the left, 300 at the right and a question mark at the top. Square B in volts: M in the middle, light of 2.40 volts, plus 0.90 from the dark M to M plus, a question mark from the excited M to M plus, minus 1.50 and plus 0.90 on the other side.")
def corners(c):
    """P9, Chapter 8, fig:nap-problem-corners. Invented; A: 46 + 300 - 330 = 16, B: 0.90 - 2.40 = -1.50."""
    assert 46 + 300 - 330 == 16 and math.isclose(0.90 - 2.40, -1.50) and math.isclose(-1.50 + 2.40, 0.90)
    page(c, FULL, 2.7)
    words(c, 0.1, 6.45, bold("A") + "  kJ/mol", pos="right")
    words(c, 6.9, 6.45, bold("B") + "  volts", pos="right")
    cycle(c, (1.55, 0.9, 5.0, 5.3), ("HA", "A$^-$", "HA*", "A$^-$*"), ("330", "300", "46", "?"), wide=1.2, moves=(None, None))
    three(c, (7.75, 0.9, 12.75, 5.3), (signed(0.90), "?"), (signed(-1.50), signed(0.90)), None, loan="2.40", wide=1.15)


@figure("p9-08-problem-two-dyes-one-partner", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A scale of volts with the negative values above. Excited giver S at minus 1.50 with a lifetime of 2.0 nanoseconds. Excited giver T at minus 0.70 with 500 nanoseconds. Partner P at minus 0.60 and partner R at minus 1.00.")
def dyes(c):
    """P9, Chapter 8, fig:nap-problem-dyes. Invented."""
    page(c, FULL, 2.7)
    s = Volts(c, 1.5, 0.4, 5.7, -1.75, -0.25)
    s.axis((-1.75, -1.5, -1.25, -1, -0.75, -0.5, -0.25), digits=2)
    words(c, 4.3, 6.4, bold("two excited dyes"), color=STAR)
    words(c, 10.6, 6.4, bold("two partners"))
    for v, name, life in ((-1.50, "S", "2.0 ns"), (-0.70, "T", "500 ns")):
        s.level(v, 2.6, 4.6, color=GIVE)
        star(c, 2.6, s.y(v) + 0.22, 0.15)
        words(c, 3.6, s.y(v) + 0.33, bold(name))
        words(c, 4.8, s.y(v), signed(v) + ", lives " + life, pos="right", color=GIVE)
    for v, name in ((-1.00, "R"), (-0.60, "P")):
        s.level(v, 9.4, 11.4, color=INK)
        words(c, 10.4, s.y(v) + 0.33, bold(name))
        words(c, 11.6, s.y(v), signed(v), pos="right")



