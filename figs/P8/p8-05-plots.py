"""P8, Chapter 5: the graphs. Stay time, two rates, what K does, the open data on butane, the heat, two gases, two kinds of seats, a power law."""

from _p8_gas import GAS, butane, heat, isostere, langmuir, line, theta
from _p8_seats import (
    FULL,
    GREY,
    INK,
    OTHER,
    PRICE,
    PULL,
    SEAT,
    Plot,
    figure,
    lines,
    math,
    np,
    page,
    way,
    words,
)

LAWS = ((298, INK, "solid"), (323, SEAT, "dashed"), (348, PRICE, "solid"))


@figure("p8-05-well-and-ladder", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Energy against the distance from the surface. A shallow valley at a large distance belongs to the weak hold. A deep valley at a short distance belongs to a real "
            "bond. The two lines cross at a low hill.")
def well(c):
    """P8, Chapter 5, fig:sts-well."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.2, 0.9, 9.0, 6.5), (0.6, 6.2), (-105, 45))
    f.axes(yticks=(0, -50, -100), xlabel="distance from the surface", ylabel="energy, kJ/mol", zero=True)
    r = np.linspace(0.6, 6.2, 900)
    weak = 20 * ((2.9 / r) ** 9 * 0.5 - 1.5 * (2.9 / r) ** 3)
    k = weak <= 45
    f.points(r[k], weak[k], color=PULL, width=1.8)
    bond = 95 * ((1 - np.exp(-1.9 * (r - 1.35))) ** 2 - 1) + 62 * (1 / (1 + np.exp(-4.5 * (r - 2.25))))
    k = (bond <= 45) & (r < 3.3)
    f.points(r[k], bond[k], color=PRICE, width=1.8, dash="dashed")
    f.text(4.25, -34, "weak hold", color=PULL)
    f.text(2.05, -84, "real bond", color=PRICE, pos="right")
    lines(c, 9.5, 6.0, ["\\textbf{Weak hold}", "the molecule stays whole,", "a shallow well, far out"], color=INK)
    lines(c, 9.5, 4.0, ["\\textbf{Real bond}", "electrons are shared,", "often a molecule breaks,", "a deep well, near"], color=INK)
    lines(c, 9.5, 1.35, ["drawn as an idea,", "not from data"], color=GREY)


@figure("p8-05-time-to-stay", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The time that a molecule stays against its hold, at 25 degrees Celsius and at 100. The time axis goes in powers of ten from a picosecond to a thousand years. The "
            "lines are straight. At 25 degrees 40 kilojoules per mole give a microsecond, 80 give ten seconds and 120 give three years.")
def stay(c):
    """P8, Chapter 5, fig:sts-stay."""
    page(c, FULL, 2.9)
    f = Plot(c, (2.2, 1.1, 9.6, 6.6), (0, 140), (-13, 11))
    f.axes(xticks=(0, 40, 80, 120), xlabel="hold $q$, kJ/mol")
    for y, s in ((-12, "picosecond"), (-9, "nanosecond"), (-6, "microsecond"), (-3, "millisecond"), (0, "second"), (3.56, "hour"), (7.5, "year"), (10.5, "1,000 years")):
        v = f.at(0, y)[1]
        c.segment((2.11, v), (2.2, v), color="ink", width=0.6)
        words(c, 2.0, v, s, pos="left", size="footnotesize")
        f.level(y, 0, 140, color="#E5E7EB", width=0.6, dash="solid")
    for t, col, dash in ((298.15, INK, "solid"), (373.15, PRICE, "dashed")):
        f.curve(lambda q, t=t: -13 + q * 1000 / (GAS * t * math.log(10)), 0, 137 if t < 300 else 140, color=col, width=1.8, dash=dash)
    for q in (10, 40, 80, 120):
        c.point(f.at(q, -13 + q * 1000 / (GAS * 298.15 * math.log(10))), color=INK, r=2.2)
    f.text(112, 8.6, "25 °C", pos="left")
    f.text(131, 3.3, "100 °C", pos="right", color=PRICE)
    lines(c, 10.4, 5.3, ["one try lasts", "$\\tau_0 = 10^{-13}$ s", "", "steps on the left:", "a factor of 1,000", "up to a second"], color=GREY)


@figure("p8-05-two-rates-cross", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Rates against the share of the seats that are taken. The rate of leaving rises in a straight line from zero. The rate of landing falls in a straight line to zero at "
            "a full surface. They cross at a share of 0.6 for one pressure. For half of the pressure the crossing is at a lower share.")
def cross(c):
    """P8, Chapter 5, fig:sts-two-rates."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.1, 1.1, 8.6, 6.0), (0, 1), (0, 1.7))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="share of the seats that are taken, $\\theta$", ylabel="molecules in one second")
    f.points([0, 1], [0, 1], color=GREY, width=1.8)
    f.points([0, 1], [1.5, 0], color=SEAT, width=1.8)
    f.points([0, 1], [0.75, 0], color=SEAT, width=1.6, dash="dashed")
    for t, y in ((0.6, 0.6), (0.75 / 1.75, 0.75 / 1.75)):
        f.upright(t, 0, y, width=0.7)
        c.point(f.at(t, y), color=INK, r=2.4)
    f.text(0.97, 1.13, "leaving", color=GREY, pos="left")
    f.text(0.2, 1.4, "landing", color=SEAT, pos="right")
    f.text(0.03, 0.85, "half the pressure", color=SEAT, pos="right")
    lines(c, 9.1, 5.3, ["Left of the dot more land", "than leave: it fills.", "", "Right of the dot more", "leave than land: it empties.", "", "At the dot both go on", "at the same rate."])


@figure("p8-05-three-k-three-curves", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Share of the seats against pressure up to 5 bar for K equal to 0.2, 1 and 5 per bar. Each curve passes one half at the pressure 1 over K. The one with K of 0.2 "
            "reaches one half at 5 bar.")
def three_k(c):
    """P8, Chapter 5, fig:sts-three-k."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.1, 1.1, 8.8, 5.8), (0, 5.2), (0, 1))
    f.axes(xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 0.5, 1), xlabel="pressure $p$, bar", ylabel="share of the seats, $\\theta$")
    f.level(0.5, width=0.7)
    for k, col, dash in ((5, INK, "solid"), (1, SEAT, "dashed"), (0.2, PRICE, "solid")):
        f.curve(lambda p, k=k: theta(k * p), color=col, width=1.8, dash=dash)
        c.point(f.at(1 / k, 0.5), color=col, r=2.4)
        f.text(5.3, float(theta(k * 5.2)), f"$K = {k}$ 1/bar", pos="right", color=col)
    lines(c, 9.0, 1.75, ["A dot marks half filling,", "at $p = 1/K$."], color=GREY)


@figure("p8-05-check-two-bar", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A curve of the share against pressure with K of 1 per bar. At 1 bar it is at one half, at 2 bar at two thirds, at 3 bar at three quarters, at 9 bar at nine tenths.")
def two_bar(c):
    """P8, Chapter 5, fig:sts-check-two-bar."""
    page(c, FULL, 2.3)
    f = Plot(c, (1.1, 1.1, 12.9, 5.1), (0, 9.6), (0, 1))
    f.axes(xticks=(0, 1, 2, 3, 5, 9), yticks=(0, 0.5, 1), xlabel="pressure $p$, bar", ylabel="share of the seats, $\\theta$")
    f.curve(theta, color=SEAT, width=1.8)
    for p, s, dx, dy in ((1, "1/2", 0.2, -0.1), (2, "2/3", 0.2, -0.1), (3, "3/4", 0.2, -0.1), (9, "9/10", 0, -0.13)):
        f.upright(p, 0, p / (1 + p), width=0.6)
        c.point(f.at(p, p / (1 + p)), color=INK, r=2.3)
        f.text(p + dx, p / (1 + p) + dy, s, pos="right" if dx else "left")


@figure("p8-05-butane-points", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Measured uptake of butane on a carbon against pressure up to 2.3 bar at 298, 323 and 348 kelvin. All three rise steeply and then more slowly. The warmer the "
            "carbon, the lower the curve.")
def points(c):
    """P8, Chapter 5, fig:sts-butane-points."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.2, 1.1, 10.4, 6.5), (0, 2.4), (0, 18))
    f.axes(xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 5, 10, 15), xlabel="pressure $p$, bar", ylabel="uptake $n$, mmol of butane in 1 g of carbon", fx="{:g}")
    for k, (t, col, _) in enumerate(LAWS):
        p, n = butane(t)
        f.dots(p, n, r=1.7, color=col, hollow=k == 1)
        f.text(2.46, float(n[-1]), f"{t} K ({t - 273} °C)", pos="right", color=col)


@figure("p8-05-butane-as-a-line", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Pressure divided by uptake against pressure for butane at three temperatures. The points lie close to three rising straight lines.")
def as_line(c):
    """P8, Chapter 5, fig:sts-butane-line."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.4, 1.1, 9.4, 6.3), (0, 2.4), (0, 0.28))
    f.axes(xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 0.1, 0.2), xlabel="pressure $p$, bar", ylabel="$p/n$, bar g/mmol")
    for k, (t, col, _) in enumerate(LAWS):
        p, n = butane(t)
        s, b, r2 = line(p[p >= 0.05], (p / n)[p >= 0.05])
        f.points([0, 2.35], [b, b + 2.35 * s], color=col, width=1.3)
        f.dots(p[p >= 0.05], (p / n)[p >= 0.05], r=1.7, color=col, hollow=k == 1)
        f.text(2.42, b + 2.35 * s, f"{t} K", pos="right", color=col)
        words(c, 10.9, 3.4 - 0.55 * k, f"{t} K: $R^2 = {r2:.3f}$", pos="right")
    lines(c, 10.9, 4.6, ["how good is", "the line?"], color=GREY)


@figure("p8-05-butane-left-over", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="What is left over: measured uptake minus the fit, at 298 kelvin. The points begin at plus 2, fall below zero at 0.3 bar, reach minus 1 near 0.9 bar and rise above "
            "zero again after 1.7 bar. They follow a curve like a smile.")
def left_over(c):
    """P8, Chapter 5, fig:sts-left-over."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.2, 1.1, 9.4, 6.0), (0, 2.4), (-2, 2.4))
    f.axes(xticks=(0, 0.5, 1, 1.5, 2), yticks=(-2, -1, 0, 1, 2), xlabel="pressure $p$, bar", ylabel="measured minus fit, mmol/g", zero=True)
    p, n = butane(298)
    m, k, _ = langmuir(p, n)
    keep = p >= 0.05
    d = (n - m * theta(k * p))[keep]
    f.dots(p[keep], d, r=1.9, color=INK)
    lines(c, 9.9, 5.4, ["fit at 298 K:", f"$n_\\mathrm{{m}} = {m:.1f}$ mmol/g", f"$K = {k:.2f}$ 1/bar", "", "If the law were right,", "the points would jump", "about zero with no order."])


@figure("p8-05-one-uptake-three-pressures", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The three butane curves at low pressure. A level line at 4 millimoles per gram cuts them at 0.051, 0.119 and 0.317 bar.")
def one_uptake(c):
    """P8, Chapter 5, fig:sts-one-uptake."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.2, 1.1, 10.2, 5.8), (0, 0.5), (0, 9))
    f.axes(xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0, 2, 4, 6, 8), xlabel="pressure $p$, bar", ylabel="uptake $n$, mmol/g")
    f.level(4, color=INK, width=0.9)
    for (t, col, dash), p4 in zip(LAWS, isostere(4), strict=True):
        p, n = butane(t)
        k = p <= 0.51
        f.points(p[k], np.minimum(n[k], 9), color=col, width=1.3, dash=dash)
        f.dots(p[k], n[k], r=1.4, color=col)
        f.upright(p4, 0, 4, color=col, width=1.2)
        c.point(f.at(p4, 4), color=col, r=2.6)
        f.text(p4 + 0.006, 0.55, f"{p4:.3g}", pos="right", color=col)
        last = float(n[k][-1])
        f.text(0.507, min(last, 8.8), f"{t} K", pos="right", color=col)


@figure("p8-05-heat-from-a-slope", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The logarithm of the pressure against one thousand over the temperature, for the uptakes 3, 4, 5, 6 and 8 millimoles per gram. Each uptake has three points on "
            "a falling, nearly straight line, and the five lines are nearly parallel.")
def slope(c):
    """P8, Chapter 5, fig:sts-slope."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.2, 1.1, 8.9, 6.3), (2.82, 3.42), (-4.2, 1.2))
    f.axes(xticks=(2.9, 3.0, 3.1, 3.2, 3.3, 3.4), yticks=(-4, -3, -2, -1, 0, 1), xlabel="$1000\\,\\mathrm{K}/T$ (348 K, 323 K and 298 K)", ylabel="$\\ln(p/\\mathrm{bar})$", fx="{:.1f}")
    x = np.array([1000 / 298.15, 1000 / 323.15, 1000 / 348.15])
    words(c, 9.4, 6.0, "uptake and heat", pos="right", color=GREY)
    for k, u in enumerate((8, 6, 5, 4, 3)):
        y = np.log(isostere(u))
        s, b, _ = line(x, y)
        f.points([2.85, 3.38], [b + 2.85 * s, b + 3.38 * s], color=GREY, width=1.0)
        f.dots(x, y, r=2.0, color=INK)
        words(c, 9.4, 5.35 - 0.6 * k, f"{u} mmol/g: {heat(u)[0]:.1f} kJ/mol", pos="right")


@figure("p8-05-heat-falls-with-filling", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The heat of adsorption of butane against uptake. It is near 31.5 kilojoules per mole from 3 to 5 millimoles per gram and falls to 27.9 at 8.5. A dashed line at "
            "22.4 marks the heat that butane gives when it becomes a liquid.")
def falls(c):
    """P8, Chapter 5, fig:sts-heat-falls."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.2, 1.1, 9.0, 5.8), (2, 9), (20, 34))
    f.axes(xticks=(2, 3, 4, 5, 6, 7, 8, 9), yticks=(20, 25, 30), xlabel="uptake $n$, mmol/g", ylabel="heat $q_\\mathrm{st}$, kJ/mol")
    u = np.array([3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5])
    f.dots(u, [heat(v)[0] for v in u], r=2.1, color=INK)
    f.level(5.352 * 4.184, color=PRICE, width=1.4)
    f.text(2.2, 21.4, "gas to liquid: 22.4", pos="right", color=PRICE)
    way(c, f.at(8.5, 22.6), f.at(8.5, 27.5), color=PULL, width=1.2)
    way(c, f.at(8.5, 27.5), f.at(8.5, 22.6), color=PULL, width=1.2)
    f.text(8.35, 25, "what the wall adds", pos="left", color=PULL)
    lines(c, 9.6, 5.0, ["First the seats that", "hold best, then", "the weaker ones.", "", "The scale does not", "begin at zero."])


@figure("p8-05-who-wins", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Shares of two gases on one surface. Gas A stays at 1 bar and gas B rises from 0 to 5 bar. The share of A falls from 0.5 to 0.17 when B holds as strongly, and to "
            "0.04 when B holds five times as strongly.")
def wins(c):
    """P8, Chapter 5, fig:sts-who-wins."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.1, 1.1, 8.4, 5.8), (0, 5), (0, 1))
    f.axes(xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 0.5, 1), xlabel="pressure of B, bar (A stays at 1 bar)", ylabel="share of the seats")
    f.curve(lambda p: 5 * p / (2 + 5 * p), color=OTHER, width=1.8)
    f.curve(lambda p: 1 / (2 + 5 * p), color=SEAT, width=1.8)
    f.curve(lambda p: 1 / (2 + p), color=SEAT, width=1.5, dash="dashed")
    f.text(5.08, 25 / 27, "B, with $K_\\mathrm{B} = 5$ 1/bar", pos="right", color=OTHER)
    f.text(5.08, 1 / 7 + 0.06, "A, beside a B with $K_\\mathrm{B} = 1$", pos="right", color=SEAT)
    f.text(5.08, 1 / 27, "A, beside the strong B", pos="right", color=SEAT)
    lines(c, 8.6, 3.6, ["$K_\\mathrm{A} = 1$ 1/bar in both cases"], color=GREY)


@figure("p8-05-two-kinds-of-seats", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A curve that is the sum of two. Few strong seats fill at once and stay level at 2. Many weak seats rise slowly. The sum rises steeply first and then slowly.")
def two_kinds(c):
    """P8, Chapter 5, fig:sts-two-kinds."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.1, 1.1, 8.6, 5.8), (0, 3), (0, 8))
    f.axes(xticks=(0, 1, 2, 3), yticks=(0, 2, 4, 6, 8), xlabel="pressure $p$, bar", ylabel="uptake $n$, mmol/g")
    f.curve(lambda p: 2 * theta(50 * p), color=PRICE, width=1.5, dash="dashed")
    f.curve(lambda p: 8 * theta(0.5 * p), color=PULL, width=1.5, dash="dashed")
    f.curve(lambda p: 2 * theta(50 * p) + 8 * theta(0.5 * p), color=INK, width=2.0)
    f.text(3.08, 2 * 150 / 151, "strong: 2 mmol/g, $K = 50$", pos="right", color=PRICE)
    f.text(3.08, 4.8, "weak: 8 mmol/g, $K = 0.5$", pos="right", color=PULL)
    f.text(3.08, 6.8, "both together", pos="right")
    lines(c, 8.8, 1.1, ["invented numbers"], color=GREY)


@figure("p8-05-power-law", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two graphs of butane on carbon at 298 kelvin with both axes in powers of ten. The points from 0.05 to 2.2 bar lie on a straight line. Below 0.03 bar the points fall "
            "under it. A dashed line of slope one shows how every real curve must begin.")
def power(c):
    """P8, Chapter 5, fig:sts-power."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.2, 1.1, 8.8, 6.5), (-2.3, 0.7), (-0.4, 1.5))
    f.axes(ylabel="uptake $n$, mmol/g")
    words(c, 5.0, 0.32, "pressure $p$, bar")
    for v in (0.01, 0.1, 1):
        u = f.at(math.log10(v), 0)[0]
        c.segment((u, 1.01), (u, 1.1), color="ink", width=0.6)
        words(c, u, 0.78, f"{v:g}", size="footnotesize")
    for v in (1, 10):
        y = f.at(0, math.log10(v))[1]
        c.segment((1.11, y), (1.2, y), color="ink", width=0.6)
        words(c, 1.0, y, str(v), pos="left", size="footnotesize")
    p, n = butane(298)
    k = p >= 0.05
    s, b, r2 = line(np.log10(p[k]), np.log10(n[k]))
    f.points([-2.3, 0.7], [b - 2.3 * s, b + 0.7 * s], color=PRICE, width=1.5)
    f.points([-2.3, -1.45], [-0.15, 0.7], color=GREY, width=1.2, dash="dashed")
    f.dots(np.log10(p), np.log10(n), r=1.7)
    f.text(-1.5, 0.83, "slope 1", color=GREY, pos="left")
    lines(c, 9.3, 5.9, ["line through the points", "from 0.05 bar on:", f"$n = {10**b:.1f}\\,p^{{\\,{s:.2f}}}$", f"$R^2 = {r2:.3f}$", "", "It never gets full,", "and at the start it is", "too steep for any gas."])

