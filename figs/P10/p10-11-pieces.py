"""P10, Chapter 11: the figures of the pieces. The yields are read from data/P10/split-yields, the half-lives from data/P10/ground-states, and the curves of
the activity are computed from the two."""

import math

from _nuclides import GROUND, KIND, STABLE, box, name, small
from _p10_nls import BACK, BETA, FILL, FINE, FULL, GREY, INK, LABEL, MARK, PALE, RUST, TEAL, W, Plot, ball, card, figure, np, page, rect, tint, way, words
from _p10_spt import BORN, BY_ELEMENT, BY_MASS, DAY, HOUR, RACE, SEVEN, YEAR, activity
from chb.figlib.ptable import ptable

SKIN = "#2B6CB0"
MASSES = range(72, 164)


def humps(c, p, color=SKIN, bars=True):
    for m in MASSES:
        y = BY_MASS[m]
        a, b = p.at(m - 0.5, 0), p.at(m + 0.5, y)
        if y > 0.02:
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(color, 0.72), color=None, layer=BACK)
    p.points([m for m in MASSES], [BY_MASS[m] for m in MASSES], color=color, width=1.4)


@figure("p10-11-two-hump-yields", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Atoms for 100 splits against the mass number from 70 to 165. Two humps of nearly the same height, between 5 and 8, one from 85 to 104 with 95 marked, and one from 130 to 149 with 139 marked. Between them, from 106 to 129, the line lies at the bottom. An arrow marks the place of equal halves near 117.")
def two(c):
    """P10, Chapter 11, fig:spt-yields."""
    page(c, FULL, 2.8)
    p = Plot(c, (1.0, 1.15, 13.0, 6.2), (70, 165), (0, 8.6))
    p.axes(xticks=range(70, 170, 10), yticks=(0, 2, 4, 6, 8), xlabel="mass number", ylabel="atoms for 100 splits")
    humps(c, p)
    for lo, hi, mean in ((70, 116, 94.9), (118, 165, 138.7)):
        s = sum(BY_MASS[m] for m in range(lo, hi))
        assert round(sum(m * BY_MASS[m] for m in range(lo, hi)) / s, 1) == mean
        p.upright(mean, 0, 7.6 if mean < 100 else 7.2)
        p.text(mean, 8.05, f"mean {mean}", size=FINE)
    way(c, p.at(117.5, 2.6), p.at(117.5, 0.25), color=RUST, width=1.3)
    p.text(117.5, 3.5, "equal halves", color=RUST)
    p.text(117.5, 2.95, "would lie here", color=RUST)


@figure("p10-11-rare-in-the-middle", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The same yields on a scale with equal factors from 0.001 to 10. The two humps are flat tops near 6. The valley between them has a flat floor from 109 to 125 between 0.01 and 0.03. Outside the humps the points fall steeply.")
def rare(c):
    """P10, Chapter 11, fig:spt-rare."""
    page(c, FULL, 2.8)
    p = Plot(c, (1.35, 1.15, 13.0, 6.2), (70, 165), (-3, 1.15))
    p.axes(xticks=range(70, 170, 10), yticks=(-3, -2, -1, 0, 1), xlabel="mass number", ylabel="atoms for 100 splits, each step ten times the one before", fy=lambda k: f"{10.0**k:g}")
    pts = [(m, math.log10(BY_MASS[m])) for m in MASSES if BY_MASS[m] >= 1e-3]
    p.points([a for a, _ in pts], [b for _, b in pts], color=SKIN, width=0.9)
    p.dots([a for a, _ in pts], [b for _, b in pts], r=1.5, color=SKIN)
    p.level(-2, 104, 130, color=RUST)
    p.text(117, -2.32, "one atom in ten thousand splits", color=RUST)
    c.arrow(p.at(112.5, math.log10(5.9)), p.at(112.5, -1.7), color=INK, width=1.2)
    p.text(113.5, 0.35, "about 500", pos="right")
    p.text(113.5, 0.0, "times less", pos="right")
    assert 450 < 6.2 / BY_MASS[117] < 550


@figure("p10-11-partners", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Above, a bar of 236 particles. Below it the same length in three parts: 95 particles in the light piece, 2 or 3 free neutrons, and 138 or 139 particles in the partner.")
def partners(c):
    """P10, Chapter 11, fig:spt-partners."""
    page(c, FULL, 2.3)
    x0, k = 0.8, 11.86 / 236
    rect(c, x0, 4.0, x0 + 236 * k, 4.75, color=INK, fill=PALE)
    words(c, W / 2, 4.375, "236 particles, the guest included")
    a, b = x0 + 95 * k, x0 + 97.5 * k
    rect(c, x0, 2.1, a, 2.85, color=TEAL, fill=tint(TEAL, 0.7))
    rect(c, b, 2.1, x0 + 236 * k, 2.85, color=BETA, fill=tint(BETA, 0.75))
    words(c, (x0 + a) / 2, 2.475, "95")
    words(c, (b + x0 + 236 * k) / 2, 2.475, "138 or 139")
    words(c, (x0 + a) / 2, 1.65, "a piece of the light hump", color=TEAL)
    words(c, (b + x0 + 236 * k) / 2, 1.65, "its partner, on the heavy hump", color=BETA)
    for x, y in ((x0, x0), (x0 + 236 * k, x0 + 236 * k), (a, a), (b, b)):
        c.segment((x, 3.95), (y, 2.9), color=GREY, width=0.8, dash="dashed")
    for i in range(3):
        ball(c, (a + b) / 2 + 0.3 * (i - 1), 1.05, 0.11, False)
    way(c, ((a + b) / 2, 2.0), ((a + b) / 2, 1.25), width=1.0)
    words(c, (a + b) / 2, 0.55, "2 or 3 neutrons fly free")


@figure("p10-11-check-read-a-yield", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Yields against the mass number on a scale with equal factors from 0.001 to 10, with lines for reading. P stands on the light hump at the mass number 99, a little above 6. Q stands on the floor of the valley at 110, between 0.02 and 0.03.")
def read(c):
    """P10, Chapter 11, fig:spt-check-yield."""
    page(c, FULL, 2.8)
    p = Plot(c, (1.35, 1.15, 13.0, 6.2), (80, 160), (-3, 1.1))
    for k in range(-3, 2):
        for d in range(1, 10):
            v = k + math.log10(d)
            if v <= 1.02:
                c.segment(p.at(80, v), p.at(160, v), color="#CBD5E1" if d > 1 else "#94A3B8", width=0.45 if d > 1 else 0.8, layer=BACK)
    for m in range(80, 161, 10):
        c.segment(p.at(m, -3), p.at(m, 1.02), color="#CBD5E1", width=0.45, layer=BACK)
    p.axes(xticks=range(80, 161, 10), yticks=(-3, -2, -1, 0, 1), xlabel="mass number", ylabel="atoms for 100 splits", fy=lambda k: f"{10.0**k:g}")
    ms = [m for m in range(80, 161) if BY_MASS[m] >= 1e-3]
    p.points(ms, [math.log10(BY_MASS[m]) for m in ms], color=SKIN, width=1.2)
    assert round(BY_MASS[99], 2) == 6.16 and round(BY_MASS[110], 3) == 0.025
    for m, s, dy in ((99, "P", -0.42), (110, "Q", 0.42)):
        u, v = p.at(m, math.log10(BY_MASS[m]))
        c.point((u, v), color=RUST, r=3.0)
        c.circle((u + 0.2, v + dy), 0.2, color=None, fill="white", layer=MARK)
        words(c, u + 0.2, v + dy, r"\textbf{" + s + "}", color=RUST)


@figure("p10-11-above-the-valley", size=(FULL, 3.5), aspect="auto", kind="map",
        alt="A part of the map of the nuclides, protons from 30 to 64 upward and neutrons from 42 to 96 to the right. The black squares of the stable nuclides run from the lower left to the upper right. The pieces at birth lie in two dark patches to the right of them, around krypton to zirconium with 54 to 60 neutrons and around tellurium to barium with 82 to 90 neutrons. A small picture of the whole map shows where the part belongs.")
def valley(c):
    """P10, Chapter 11, fig:spt-above-valley."""
    page(c, FULL, 3.5)
    s, x0, y0, z0, n0 = 0.205, 1.0, 1.1, 30, 42

    def corner(z, n):
        return x0 + s * (n - n0), y0 + s * (z - z0)

    steps = ((3.0, "#9A3412"), (1.0, "#EA7B3C"), (0.1, "#FBD0AE"))
    for (z, n), k in KIND.items():
        if 30 <= z <= 64 and 42 <= n <= 96:
            u, v = corner(z, n)
            y = BORN.get((z, z + n), 0.0)
            col = "#1F2328" if k == "stable" else next((h for low, h in steps if y >= low), "#E9ECF0")
            box(c, u, v, u + s, v + s, col, color="white", width=0.4)
    for z in range(30, 65, 5):
        c.text((x0 - 0.12, corner(z, n0)[1] + s / 2), str(z), pos="left", gap=0, size=FINE, tick=True)
    for n in range(45, 97, 5):
        c.text((corner(z0, n)[0] + s / 2, y0 - 0.25), r"\strut " + str(n), size=FINE, tick=True)
    words(c, x0 + 5.6, 0.35, "neutrons")
    words(c, 0.1, 8.6, "protons", pos="right")
    for z, m, dx, dy in ((56, 144, 1.35, -0.75), (36, 89, 1.55, -0.55)):
        u, v = corner(z, m - z)
        rect(c, u, v, u + s, v + s, color=BETA, width=1.8, layer=LABEL)
        c.segment((u + s, v), (u + dx - 0.1, v + dy + 0.2), color=BETA, width=0.9)
        words(c, u + dx, v + dy, name(z, m), color=BETA)
    x, y = 1.35, 7.45
    for h, t in (("#1F2328", "stable"), (steps[0][1], "3 or more for 100 splits"), (steps[1][1], "1 to 3"), (steps[2][1], "0.1 to 1"), ("#E9ECF0", "less, or none")):
        rect(c, x, y - 0.11, x + 0.22, y + 0.11, color=None, fill=h)
        words(c, x + 0.35, y, t, pos="right", size=FINE)
        y -= 0.42
    small(c, 10.1, 1.35, 3.0, (30, 64, 42, 96))
    words(c, 11.6, 3.55, "the whole map", size=FINE, color=GREY)


CHAINS = {95: ((37, "0.38 s"), (38, "23.9 s"), (39, "10.3 min"), (40, "64.0 d"), (41, "35.0 d"), (42, "")),
          137: ((52, "2.5 s"), (53, "24.5 s"), (54, "3.8 min"), (55, "30.1 a"), (56, "")),
          140: ((54, "13.6 s"), (55, "64 s"), (56, "12.8 d"), (57, "1.68 d"), (58, ""))}


@figure("p10-11-walk-to-stable", size=(FULL, 3.2), aspect="auto", kind="map",
        alt="Three stairs, one step up for each beta. Mass number 95: rubidium 0.38 s, strontium 23.9 s, yttrium 10.3 min, zirconium 64.0 d, niobium 35.0 d, molybdenum stable. Mass number 137: tellurium 2.5 s, iodine 24.5 s, xenon 3.8 min, caesium 30.1 a, barium stable. Mass number 140: xenon 13.6 s, caesium 64 s, barium 12.8 d, lanthanum 1.68 d, cerium stable. The slowest step of each is dark.")
def stairs(c):
    """P10, Chapter 11, fig:spt-walk."""
    page(c, FULL, 3.2)
    slow = {95: 40, 137: 55, 140: 56}
    for i, (m, chain) in enumerate(CHAINS.items()):
        x0 = 0.35 + 4.4 * i
        words(c, x0 + 1.9, 7.6, f"mass number {m}")
        n = len(chain)
        for j, (z, t) in enumerate(chain):
            row = GROUND[(z, m - z)]
            if t:
                num, unit = t.split()
                sec = {"s": 1.0, "min": 60.0, "d": DAY, "a": YEAR}[unit]
                assert abs(float(row["half_life_s"]) / sec / float(num) - 1) < 0.02, (z, m, row["half_life_s"])
            else:
                assert (z, m - z) in STABLE
            y = 0.55 + 1.12 * (j + 6 - n)
            x = x0 + 0.42 * (j + (6 - n) * 0.5)
            last = not t
            col = INK if last else RUST if z == slow[m] else BETA
            fill = "#1F2328" if last else tint(RUST, 0.55) if z == slow[m] else tint(BETA, 0.86)
            c.rounded_rect(x, y, x + 1.25, y + 0.66, 0.08, color=col, fill=fill, width=1.1, layer=FILL)
            words(c, x + 0.62, y + 0.33, name(z, m), color="white" if last else INK)
            words(c, x + 1.36, y + 0.33, t if t else "stable", pos="right", color=RUST if z == slow[m] else INK)
            if j < n - 1:
                way(c, (x + 0.62, y + 0.7), (x + 0.86, y + 1.1), color=BETA, width=1.2)


@figure("p10-11-pieces-in-the-table", size=(FULL, 3.4), aspect="auto", kind="periodic-table",
        alt="The Periodic Table with the pieces at the moment of birth. Dark, with more than 10 atoms for 100 splits: krypton, rubidium, strontium, yttrium, zirconium, and tellurium, iodine, xenon, caesium, barium. Lighter: selenium, bromine, niobium, molybdenum, tin, antimony, lanthanum, cerium. Nearly white: technetium to indium, gallium to arsenic, praseodymium and neodymium. All others have less than 0.01 or none.")
def table(c):
    """P10, Chapter 11, fig:spt-table."""
    vals = {s: v for s, v in BY_ELEMENT.values() if v >= 0.01 and s not in ("H", "He")}
    vals = {k: min(v, 20.0) for k, v in vals.items()}
    ptable(c, vals, steps=[0.01, 1, 3, 10, 20], title="atoms for 100 splits, at birth", missing="below 0.01")


@figure("p10-11-look-like-food", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three cards. Left: potassium above caesium, both with the charge 1+, taken in by all cells. Middle: calcium above strontium, both with the charge 2+, built into bone. Right: plain iodine-127 above iodine-131, both with the charge 1-, stored in the thyroid gland.")
def food(c):
    """P10, Chapter 11, fig:spt-food."""
    page(c, FULL, 2.6)
    # radii of the ions in pm, for the sizes of the balls: K 138, Cs 167, Ca 100, Sr 118, I 220 (Shannon)
    rows = ((r"K$^+$", "Cs$^+$", 138, 167, "potassium", "caesium-137", "goes into all cells", RACE["Cs"], "relatives"),
            (r"Ca$^{2+}$", "Sr$^{2+}$", 100, 118, "calcium", "strontium-90", "is built into bone", RACE["Sr"], "relatives"),
            (r"$^{127}$I$^-$", r"$^{131}$I$^-$", 220, 220, "plain iodine", "iodine-131", "is stored in the thyroid", RACE["I"], "the same"))
    for i, (a, b, ra, rb, na, nb, where, col, how) in enumerate(rows):
        x = 0.25 + 4.4 * i
        card(c, x, 0.4, x + 4.16, 6.25)
        for r, y, s, t, h in ((ra, 5.1, a, na, GREY), (rb, 2.85, b, nb, col)):
            c.circle((x + 1.05, y), 0.0038 * r, color=h, fill=tint(h, 0.75), width=1.3, layer=FILL)
            words(c, x + 1.05, y, s, size="small")
            words(c, x + 2.0, y, t, pos="right", color=INK if h == GREY else h)
        words(c, x + 2.0, 3.98, how, pos="right", size=FINE, color=GREY)
        c.segment((x + 1.05, 3.8), (x + 1.05, 4.15), color=GREY, width=1.0, arrow="<->")
        words(c, x + 2.08, 1.15, where)


@figure("p10-11-who-counts-when", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Activity of seven pieces in Bq for a million million splits, against the time from an hour to 300 years, both scales with equal factors. Each curve is flat and then falls. On top one after the other: molybdenum-99, barium-140, zirconium-95, cerium-144, and after four years caesium-137 with strontium-90 close below it.")
def race(c):
    """P10, Chapter 11, fig:spt-who-counts."""
    page(c, FULL, 3.4)
    t0, t1 = math.log10(HOUR), math.log10(300 * YEAR)
    p = Plot(c, (1.35, 1.2, 12.3, 7.75), (t0, t1), (-1, 5.55))
    p.axes(yticks=range(-1, 6), ylabel="activity in Bq for $10^{12}$ splits \\quad (model, with measured yields and half-lives)", fy=lambda k: f"{10.0**k:,.0f}" if k >= 0 else "0.1")
    for t, s in ((HOUR, "1 hour"), (DAY, "1 day"), (30 * DAY, "1 month"), (YEAR, "1 year"), (10 * YEAR, "10 years"), (100 * YEAR, "100 years")):
        u = p.at(math.log10(t), 0)[0]
        c.segment((u, 1.11), (u, 7.6), color="#CBD5E1", width=0.6, layer=BACK)
        words(c, u + (0.15 if t == HOUR else 0), 0.82, s, size=FINE)
    words(c, 6.8, 0.33, "time after the splits")
    x = np.linspace(t0, t1, 500)
    ys = np.array([np.log10(np.maximum(activity(k, 10**x), 1e-9)) for k in range(7)])
    for k, (s, z, m, _, _) in enumerate(SEVEN):
        on = ys[k] >= -1
        p.points(x[on], ys[k][on], color=RACE[s], width=1.4)
    top = ys.max(axis=0)
    p.points(x, top + 0.09, color="#FCD34D", width=5.0, layer=BACK)
    left = p.at(t0, 0)[0]
    for k, (s, z, m, _, _) in enumerate(SEVEN):
        y = p.at(0, float(ys[k][0]))[1]
        words(c, left + (1.0 if s == "Ba" else 0.12), y + (0.21 if s in ("Ba", "Cs") else -0.23), name(z, m), pos="right", color=RACE[s])
    words(c, 9.2, 7.2, "yellow band: the leader", color=GREY, size=FINE)


@figure("p10-11-check-sort-by-time", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A scale of time from an hour to 300 years with equal factors, with three marks: one hour, one month, one century. Above it four curves without names, W, X, Y and Z, each flat at first and then falling, one after the other.")
def moments(c):
    """P10, Chapter 11, fig:spt-check-time."""
    page(c, FULL, 2.6)
    t0, t1 = math.log10(0.5 * HOUR), math.log10(300 * YEAR)
    p = Plot(c, (1.1, 1.3, 12.8, 6.0), (t0, t1), (-0.6, 5.7))
    p.axes(ylabel="activity, each step ten times the one before")
    for k in range(6):
        c.segment((1.02, p.at(0, k)[1]), (1.1, p.at(0, k)[1]), width=0.6)
    x = np.linspace(t0, t1, 400)
    for k, s, col, dx in ((0, "W", GREY, 0.2), (2, "X", TEAL, 0.2), (4, "Y", BETA, 0.2), (5, "Z", RUST, 0.2)):
        y = np.log10(np.maximum(activity(k, 10**x), 1e-9))
        on = y >= -0.6
        p.points(x[on], y[on], color=col, width=1.5)
        u, v = p.at(t0, float(y[0]))
        words(c, u + dx, v + 0.22, r"\textbf{" + s + "}", color=col)
    for t, s in ((HOUR, "one hour"), (30 * DAY, "one month"), (100 * YEAR, "one century")):
        u = p.at(math.log10(t), 0)[0]
        c.segment((u, 1.3), (u, 6.0), color=INK, width=0.9, dash="dashed", layer=BACK)
        words(c, u, 0.95, s)
    words(c, 6.9, 0.42, "time after the splits, on a scale with equal factors")


@figure("p10-11-problem-chain-of-140", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Activity as a part of the first activity of barium against the time from 0 to 30 days. Barium-140 falls from 1 to 0.2. Lanthanum-140 begins at 0, rises, crosses the line of barium between 5 and 6 days at its top at 0.73, and then stays a little above it.")
def chain(c):
    """P10, Chapter 11, fig:spt-problem-140."""
    page(c, FULL, 2.7)
    a, b = math.log(2) / 12.751, math.log(2) / 1.6786
    p = Plot(c, (1.1, 1.15, 13.0, 6.0), (0, 30), (0, 1.05))
    for t in range(0, 31):
        c.segment(p.at(t, 0), p.at(t, 1.0), color="#E5E7EB", width=0.5 if t % 5 else 0.9, layer=BACK)
    p.axes(xticks=range(0, 31, 5), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), xlabel="days", ylabel="activity, first activity of barium = 1", fy="{:.1f}")
    p.curve(lambda t: np.exp(-a * t), color=RACE["Ba"], width=1.6)
    p.curve(lambda t: b / (b - a) * (np.exp(-a * t) - np.exp(-b * t)), color=RUST, width=1.6)
    t = math.log(b / a) / (b - a)
    assert round(t, 2) == 5.65 and round(math.exp(-a * t), 3) == 0.735
    p.text(2.2, 0.95, "barium-140", color=RACE["Ba"], pos="right")
    p.text(11.5, 0.68, "lanthanum-140", color=RUST, pos="right")
    p.text(29.5, 0.95, "model", color=GREY, pos="left")

