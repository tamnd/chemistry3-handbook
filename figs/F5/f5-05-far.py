"""F5, Chapter 5, Section 2, second half: walks from good and bad starts, a step made smaller, and a long thin valley."""

from _f5_05 import CHOSEN, FILL, FULL, LOST, RAW, STRUT, T21, Y21, cross, dye_left, enzyme, figure, fit_runs, frame, np, page, tint, total, whole

# "height from 1 and k from 6" as the Go program prints it: the numbers from the second step on are made by rounding (see the text)
PRINTED = (6, -6.514, -6.514, -6.266, -5.614, -2.482)


def s21(k):
    return total(lambda t: np.exp(-k * t), T21, Y21)


def plain(k, most=60):
    """The walk for k alone, with each step in full."""
    out = [k]
    for _ in range(most):
        e = np.exp(-k * T21)
        j, r = -T21 * e, Y21 - e
        d = float((j * r).sum() / (j * j).sum())
        k += d
        out.append(k)
        if abs(d) < 1e-9:
            break
    return out


NEAR, FAR = plain(0.3), plain(6.0)
assert [f"{k:.3f}" for k in NEAR[1:5]] == ["0.635", "0.897", "0.992", "1.000"]
assert [f"{k:.3f}" for k in (FAR[1], FAR[2], FAR[25], FAR[29], FAR[30])] == ["-6.336", "-6.085", "-0.128", "0.977", "1.000"]


@figure("f5-05-walk-of-the-fit", size=(FULL, 2.6), kind="graph",
        alt="The constant k against the number of the step, for two walks from k 6. The blue one, with k alone, falls to minus 6.3 and climbs in 30 even steps back to 1. The orange one, "
            "with height and k, stays near minus 6 for four steps, is at minus 2.5 at the fifth and leaves the plot upwards at the sixth: 67,084.")
def walks(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 32), (-7, 7), (1.1, 0.85, 11.6, 5.75))
    f.axes(r"\text{step}", "k", "", "1/min", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(-6, -3, 0, 3, 6), xat=-7, over=0.2)
    c.segment(f(0, 1), f(32, 1), color="muted", width=1.0, dash="dashed")
    c.text(f(10.5, 1), STRUT + "the right answer, 1", pos="above", gap=2, color=RAW)
    c.path([tuple(f(i, k)) for i, k in enumerate(FAR[:31])], color=CHOSEN, width=0.9)
    for i, k in enumerate(FAR[:31]):
        f.point(i, k, color=CHOSEN, r=1.8)
    up = f(6, 6.9)
    c.path([tuple(f(i, k)) for i, k in enumerate(PRINTED)], color=LOST, width=0.9, dash="dashed")
    for i, k in enumerate(PRINTED[1:], 1):
        x, y = f(i, k)
        c.polygon([(x - 0.09, y - 0.09), (x + 0.09, y - 0.09), (x + 0.09, y + 0.09), (x - 0.09, y + 0.09)], fill=LOST, color=LOST, width=0.5)
    c.arrow(f(5, -2.48), tuple(up), color=LOST, width=1.4)
    c.text(f(6.4, 5.6), STRUT + "height and k: 67,084, lost", pos="right", gap=0, color=LOST)
    c.text(f(18.2, -3.3), STRUT + "k alone: home after 30 steps", pos="right", gap=0, color=CHOSEN)


PARTS = [(6 + p * (FAR[1] - 6), p) for p in (1, 0.5, 0.25)]
assert f"{s21(6):.2f} {s21(PARTS[1][0]):.0f} {s21(PARTS[2][0]):.2f}" == "1.48 35 0.80" and 1e22 < s21(PARTS[0][0]) < 1.2e22
assert f"{PARTS[1][0]:.2f} {PARTS[2][0]:.1f}" == "-0.17 2.9"


@figure("f5-05-step-made-smaller", size=(FULL, 2.6), kind="graph",
        alt="S on a logarithmic axis against k from minus 7 to 7. The line falls steeply from ten to the 23 at the left to a sharp hole at k 1 and rises to about 1.5 at the right. From the start at k 6 three arrows lead to the left: "
            "the full step to minus 6.3, where S is ten to the 22, the half to minus 0.17 with S 35, the quarter to 2.9 with S 0.80.")
def smaller(c):
    page(c, FULL, 2.6)
    f = frame(c, (-7, 7), (-3, 24), (1.35, 0.85, 11.8, 5.75))
    f.axes("k", "S", "1/min", "", xticks=(-6, -4, -2, 0, 1, 2, 4, 6), yticks=(0, 5, 10, 15, 20), over=0.2, xat=-3,
           yticklabels=("1", "10^5", "10^{10}", "10^{15}", "10^{20}"))
    for a, b in ((-7, 0.985), (1.015, 7)):
        f.curve(lambda k: max(-3.0, float(np.log10(s21(k) + 1e-9))), a, b, color="ink", width=1.4, n=400)
    y0 = float(np.log10(s21(6)))
    for (k, p), h, words, colour in zip(PARTS, (13.2, 8.6, 4.4), ("full step: far uphill", "half: still uphill", "a quarter: lower, go"), (LOST, LOST, CHOSEN), strict=True):
        s = float(np.log10(s21(k)))
        a, b = f(6, y0 + 0.4), f(k, s)
        c.path([tuple(a), tuple(f(6, h)), tuple(f(k, h))], color=colour, width=1.0, dash="dashed")
        c.arrow(f(k, h), (b[0], b[1] + (0.12 if s < h else -0.12)), color=colour, width=1.2)
        c.text(f(5.7, h), STRUT + words, pos="above left", gap=2, color=colour)
        f.point(k, s, color=colour, r=2.6)
    f.point(6, y0, color="ink", r=2.6)
    c.text(f(6.25, 2.6), STRUT + "start", pos="right", gap=0)


@figure("f5-05-when-to-stop", size=(FULL, 2.4), kind="graph",
        alt="The distance of k from 1 on a logarithmic axis against the number of the step. From 0.3 the points fall faster and faster: 0.4, 0.1, 0.008, 0.00005 and then below ten to the minus 8. From 6 they stay between 7 and 1 for 25 steps "
            "and then fall in the same way.")
def stop(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 32), (-9, 1.3), (1.5, 0.85, 11.7, 5.2))
    f.axes(r"\text{step}", r"|k-1|", "", "1/min", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(-8, -6, -4, -2, 0), over=0.2, xat=-9,
           yticklabels=("10^{-8}", "10^{-6}", "10^{-4}", "0.01", "1"))
    for way, colour, dash in ((NEAR, CHOSEN, "solid"), (FAR, LOST, "dashed")):
        p = [(i, float(np.log10(abs(k - 1)))) for i, k in enumerate(way) if abs(k - 1) > 1e-9]
        c.path([tuple(f(*q)) for q in p], color=colour, width=0.9, dash=dash)
        for q in p:
            f.point(*q, color=colour, r=1.9)
    c.text(f(6.0, -5), STRUT + "from 0.3: it dives", pos="right", gap=0, color=CHOSEN)
    c.text(f(6.0, -1.1), STRUT + "from 6: it creeps for 25 steps", pos="right", gap=0, color=LOST)


def ring(level):
    """The closed line S = level around the lowest place, by halving on 90 rays."""
    w, out, runs = whole(), [], enzyme().values()
    x, y = np.concatenate([a for a, _ in runs]), np.concatenate([b for _, b in runs])
    s0 = np.concatenate([np.full(len(a), b[0]) for a, b in runs])
    for a in np.linspace(0, 2 * np.pi, 90, endpoint=False):
        # rays in the slanted frame of the two uncertainties, so that the points are spread along the valley
        u, v = np.cos(a), np.sin(a)
        d = np.array([w.u[0] * u, w.u[1] * (w.tied * u + np.sqrt(1 - w.tied ** 2) * v)])
        lo, hi = 0.0, 60.0
        for _ in range(22):
            m = (lo + hi) / 2
            q = w.p + m * d
            ok = q[0] > 1 and total(lambda t, q=q: dye_left(s0, q[0], q[1], t), x, y) < level
            lo, hi = (m, hi) if ok else (lo, m)
        out.append(tuple(w.p + lo * d))
    return out


WALK = fit_runs(tuple(enzyme()), start=(12, 0.3)).way


@figure("f5-05-valley-of-two", size=(FULL, 2.8), kind="graph",
        alt="A map with K_M from 10 to 50 micromole per litre across and V from 0.25 to 0.75 upwards. Four closed lines of equal S lie inside each other, long and thin, from lower left to upper right. The dots of the walk begin at 12 and 0.3 "
            "and end at the cross in the middle, at 30.2 and 0.551.")
def map_of_two(c):
    page(c, FULL, 2.8)
    w = whole()
    f = frame(c, (8, 52), (0.25, 0.76), (1.2, 0.95, 11.0, 6.2))
    f.axes(r"K_\mathrm{M}", "V", "µmol/L", "µmol/(L s)", xticks=(10, 20, 30, 40, 50), yticks=(0.3, 0.4, 0.5, 0.6, 0.7), over=0.2)
    for times, shade in ((8, 0.88), (4, 0.78), (2, 0.62), (1.2, 0.4)):
        c.path([tuple(f(*p)) for p in ring(times * w.s)], closed=True, color=RAW, width=0.7, fill=tint(RAW, shade), layer=FILL)
    c.path([tuple(f(*p)) for p in WALK], color=CHOSEN, width=1.0)
    for p in WALK[:-1]:
        f.point(*p, color=CHOSEN, r=2.2)
    cross(c, *f(*w.p), r=0.13, color="ink")
    c.text(f(13.0, 0.29), STRUT + "start", pos="right", gap=0, color=CHOSEN)
    c.text(f(29.8, 0.4), STRUT + "lowest place", pos="right", gap=0)
    c.text(f(29.8, 0.37), STRUT + "30.2 and 0.551", pos="right", gap=0)
    c.arrow(f(33, 0.42), f(30.8, 0.535), color="ink", width=0.9)


@figure("f5-05-check-walk", size=(FULL, 2.1), kind="graph",
        alt="An invented curve of S against k. It falls steeply from the left through the point A to a lowest place, rises again and becomes flat and high at the right. B is a little to the right of the lowest place, C on the flat part.")
def three_places(c):
    page(c, FULL, 2.1)
    f = frame(c, (0, 10), (0, 1), (1.1, 0.85, 11.8, 4.5))
    f.axes("k", "S", "", "", xticks=(), yticks=(), over=0.2)

    def s(k):
        return 0.82 * (1 - np.exp(-0.9 * (k - 2.6))) ** 2 + 0.06
    a = next(k for k in np.linspace(0, 3, 900) if s(k) < 1)
    f.curve(s, a, 10, color="ink", width=1.6)
    for k, name, pos in ((1.95, "A", "right"), (2.85, "B", "below right"), (8.6, "C", "below")):
        f.point(k, s(k), color=CHOSEN, r=2.8)
        c.text(f(k, s(k)), r"\textbf{" + name + "}", pos=pos, gap=6)
    c.text(f(5.1, 0.12), STRUT + "invented", color=RAW)
