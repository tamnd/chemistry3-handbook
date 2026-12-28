"""P9, Chapter 5: the unknown against a reference, and the counter of photons whose yield moved."""

from _p9_05 import (
    BACK,
    FILL,
    FULL,
    GREY,
    INK,
    LIGHT,
    MARK,
    REF,
    RULER,
    UNKNOWN,
    WRONG,
    Plot,
    W,
    bold,
    card,
    figure,
    flask,
    grid,
    lamp,
    lines,
    np,
    page,
    ray,
    step,
    taken,
    words,
)


def note(c, x0, y0, x1, y1, name, texts, gap=0.46):
    """A sheet of paper with a letter in its corner."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="#FBFAF5", color=GREY, width=0.9, layer=FILL)
    c.circle((x0 + 0.4, y1 - 0.4), 0.25, fill=INK, color=INK)
    words(c, x0 + 0.4, y1 - 0.4, bold(name), color="white")
    lines(c, x0 + 0.85, y1 - 0.4, texts, gap, pos="right")


@figure("p9-05-two-flasks-one-lamp", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Two rows. Above, a lamp sends light into a flask with the reference, and its product and its known yield give the photons that arrived. Below, the same lamp shines for the "
            "same time into a flask with the unknown, and the photons and its product give its yield.")
def two(c):
    page(c, 2.5)
    for y, color, fill, name, first, second in ((3.35, REF, "#FDE68A", "reference", ["its product is counted,", "its yield is known"], ["so many photons", "arrived"]),
                                                (0.35, UNKNOWN, "#BFDBFE", "unknown", ["its product is counted,", "the photons are known"], ["so large is", "its yield"])):
        lamp(c, 1.55, y + 0.95, 0.95)
        ray(c, (1.8, y + 0.95), (3.55, y + 0.95), width=2.6)
        flask(c, 4.45, y + 0.25, 1.05, fill, 0.6)
        words(c, 4.45, y + 0.52, name)
        step(c, (5.45, y + 0.95), (6.05, y + 0.95), GREY)
        card(c, 6.15, y + 0.3, 9.75, y + 1.6, color, 0.92)
        lines(c, 7.95, y + 1.18, first)
        step(c, (9.85, y + 0.95), (10.4, y + 0.95), GREY)
        card(c, 10.5, y + 0.3, W - 0.1, y + 1.6, color, 0.8)
        lines(c, (10.5 + W - 0.1) / 2, y + 1.18, second)
    words(c, 2.6, 3.0, "the same lamp for the same time", color=LIGHT)
    c.path([(12.0, 3.6), (12.0, 2.95), (7.95, 2.95), (7.95, 2.05)], color=REF, width=1.6, arrow="->")
    words(c, 10.0, 3.2, "the photons go down", color=REF)


@figure("p9-05-absorbed-not-sent", size=(FULL * 0.9, 2.6), aspect="auto", kind="graph",
        alt="A curve that starts steeply at zero, reaches 0.90 at the absorbance 1 and bends toward 1. A dashed straight line leaves it early and passes 1 at the absorbance 0.43.")
def absorbed(c):
    c.view(0, 0.9 * W, 0, 6.6)
    f = Plot(c, (1.2, 1.2, 0.9 * W - 0.3, 5.7), (0, 2.5), (0, 1.12))
    f.axes([0, 0.5, 1, 1.5, 2, 2.5], [0, 0.25, 0.5, 0.75, 1], "absorbance $A$", "share of the light that is taken")
    a = np.linspace(0, 2.5, 200)
    assert round(float(taken(1)), 2) == 0.90 and 2.302 < np.log(10) < 2.303
    c.path([f.at(0, 1), f.at(2.5, 1)], color=GREY, width=0.9, layer=BACK)
    f.curve(a, taken(a), LIGHT, 2.2)
    f.curve([0, 1.12 / np.log(10)], [0, 1.12], WRONG, 1.5, "dashed")
    f.text(0.5, 1.12, r"the line $2.303\,A$", "right", dy=-0.2, color=WRONG)
    f.text(1.5, 0.90, r"$1-10^{-A}$", "center", dy=-0.55, color=LIGHT)
    for x, y in ((0.1, 0.206), (0.5, 0.684), (1, 0.9), (2, 0.99)):
        assert round(float(taken(x)), 3) == y
        c.circle(f.at(x, y), 0.075, fill=LIGHT, color=LIGHT, layer=MARK)
    c.path([f.at(1, 0), f.at(1, 0.9)], color=GREY, width=0.9, dash="dashed")
    f.text(1, 0.4, "at 1: 90 percent", "right", dx=0.15)
    f.text(0.1, 0.206, "at 0.1: 21 percent", "right", dx=0.25, dy=-0.1)


def two_lines(c, high, dyes, xs, ys, top, name, wide=0.95):
    c.view(0, wide * W, 0, high)
    f = Plot(c, (1.35, 1.2, wide * W - 0.4, high - 0.75), (0, top[0]), (0, top[1]))
    f.axes(xs, ys, "share of the light that is taken", name)
    for slope, shares, color, shape, _ in dyes:
        f.curve([0, top[0] * 0.98], [0, slope * top[0] * 0.98], color, 1.3)
        for x in shares:
            f.mark(x, slope * x, color, full=False, shape=shape)
    return f


@figure("p9-05-area-against-absorbance", size=(FULL * 0.95, 2.6), aspect="auto", kind="graph",
        alt="Photons counted against the share of light taken. Open rings of the reference lie on a steep line through zero with the slope 4.50, open squares of the unknown on a "
            "flatter line with the slope 2.75.")
def slopes(c):
    shares = [0.03, 0.055, 0.08, 0.105]
    assert round(0.90 * 2.75 / 4.50, 2) == 0.55
    f = two_lines(c, 6.6, [(4.50, shares, REF, "dot", ""), (2.75, shares, UNKNOWN, "square", "")], [0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12], [0, 0.1, 0.2, 0.3, 0.4, 0.5], (0.12, 0.55),
                  "photons counted, in the units of the detector")
    f.text(0.066, 0.42, "reference: slope 4.50", "left", color=REF)
    f.text(0.085, 0.155, "unknown: slope 2.75", "right", color=UNKNOWN)
    f.text(0.119, 0.04, "invented", "left", color=GREY)


@figure("p9-05-check-unknown-dye", size=(FULL * 0.85, 2.4), aspect="auto", kind="graph",
        alt="Two straight lines through zero with open marks. At the share 0.10 the reference stands at 300 counts and the other dye at 120 counts.")
def unknown(c):
    shares = [0.025, 0.05, 0.075, 0.1]
    assert round(0.60 * 1200 / 3000, 2) == 0.24
    f = two_lines(c, 6.1, [(3000, shares, REF, "dot", ""), (1200, shares, UNKNOWN, "square", "")], [0, 0.025, 0.05, 0.075, 0.1], [0, 60, 120, 180, 240, 300], (0.11, 330), "photons counted", 0.85)
    f.text(0.068, 260, "reference", "left", color=REF)
    f.text(0.085, 60, "the other dye", "center", color=UNKNOWN)


@figure("p9-05-physical-or-chemical", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table with two columns. A detector: gives a number at once; sees only a flat spot; must be compared with a standard. A reaction with a known yield: fills the same flask; adds up all "
            "light; hangs on the yield that somebody measured.")
def ways(c):
    page(c, 2.55)
    xs, ys = grid(c, 0.1, 6.35, [2.5, 5.35, 5.4], [0.65, 1.8, 1.25, 1.25, 1.25], GREY)
    words(c, xs[1] + 2.67, ys[0], bold("a detector"))
    words(c, xs[2] + 2.7, ys[0], bold("a reaction"))
    for k, name in enumerate(["what it is", "its good side", "its weak side", "asks for"], 1):
        words(c, xs[0] + 0.12, ys[k], bold(name), "right")
    y = ys[1]
    ray(c, (xs[1] + 0.35, y), (xs[1] + 1.55, y), width=2.4)
    c.polygon([(xs[1] + 1.6, y - 0.6), (xs[1] + 1.8, y - 0.6), (xs[1] + 1.8, y + 0.6), (xs[1] + 1.6, y + 0.6)], fill="#111827", color=INK)
    lines(c, xs[1] + 2.1, y + 0.22, ["a black plate that gets", "warm, or a photodiode"], pos="right")
    ray(c, (xs[2] + 0.25, y), (xs[2] + 0.95, y), width=2.4)
    flask(c, xs[2] + 1.7, y - 0.72, 0.78, "#FDE68A", 0.6)
    lines(c, xs[2] + 2.6, y + 0.22, ["a solution that", "changes in light"], pos="right")
    for k, left, right in ((2, ["gives its number at once,", "for each colour"], ["stands in the same flask and", "adds up all the light in it"]),
                           (3, ["sees only the light", "that meets a flat spot"], ["you have to stop", "and count the product"]),
                           (4, ["a comparison with a", "national standard"], ["a yield that somebody", "has measured before"])):
        lines(c, xs[1] + 0.2, ys[k] + 0.22, left, pos="right")
        lines(c, xs[2] + 0.2, ys[k] + 0.22, right, pos="right")


@figure("p9-05-a-century-of-counters", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="A line of time from 1950 to 2025 with seven papers: 1953 Parker, 1956 Hatchard and Parker, 1964 Lee and Seliger, 2007 Goldstein and co-workers, 2011 Bolton and co-workers, "
            "2018 Straub and co-workers, 2021 Rabani and co-workers.")
def century(c):
    page(c, 2.65)

    def at(year):
        return 0.5 + (year - 1950) / 75 * (W - 1.0)

    y = 3.15
    c.path([(0.2, y), (W - 0.15, y)], color=INK, width=1.6, arrow="->")
    for year in range(1950, 2026, 10):
        c.segment((at(year), y - 0.1), (at(year), y + 0.1), color=INK, width=0.9)
        words(c, at(year), y - 0.33, str(year), size="footnotesize", tick=True)
    papers = [(1953, 0.1, 3.3, 4.6, ["C. A. Parker", "the first try"], REF), (1956, 0.1, 4.35, 0.3, ["C. G. Hatchard, C. A. Parker", "yields for 12 colours,", "254 to 578 nm"], REF),
              (1964, 3.65, 7.0, 4.45, ["J. Lee, H. H. Seliger", "against a detector", "at 366 nm: 1.26"], REF),
              (2007, 7.5, 10.35, 4.45, ["S. Goldstein and", "co-workers", "with peroxide"], UNKNOWN), (2011, 5.3, 9.45, 0.3, ["J. R. Bolton and co-workers", "a new value near 254 nm:", "1.39 and not 1.25"], REF),
              (2018, 9.6, W - 0.1, 0.3, ["S. Straub and co-workers", "the first moments", "of the iron salt"], REF), (2021, 10.6, W - 0.1, 4.45, ["J. Rabani and", "co-workers", "a review"], INK)]
    for year, x0, x1, y0, texts, color in papers:
        high = 0.44 * len(texts) + 0.72
        card(c, x0, y0, x1, y0 + high, color, 0.93)
        words(c, x0 + 0.12, y0 + high - 0.27, bold(str(year)), "right", color)
        lines(c, x0 + 0.12, y0 + high - 0.68, texts, 0.42, pos="right")
        x = at(year)
        u = min(max(x, x0 + 0.2), x1 - 0.2)
        c.path([(x, y), (x, y + 0.75 if y0 > y else y - 0.65), (u, y0 if y0 > y else y0 + high)], color=color, width=1.0)
        c.circle((x, y), 0.09, fill=color, color=color, layer=MARK)


@figure("p9-05-ruler-moves", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two panels with yields of iron. On the left, between 238 and 258 nm, dots with bars at 1.38 to 1.45, a diamond for the recommended 1.39, and one lone dot of 1956 at 1.25. On the right "
            "a dot at 366 nm at 1.26.")
def moves(c):
    page(c, 2.6)
    f = Plot(c, (1.2, 1.2, 9.6, 5.75), (238, 258), (1.2, 1.5))
    f.axes([240, 245, 250, 255], [1.2, 1.25, 1.3, 1.35, 1.4, 1.45, 1.5], "wavelength in nm", "iron(II) for each photon", fy="{:.2f}")
    g = Plot(c, (10.4, 1.2, W - 0.3, 5.75), (360, 372), (1.2, 1.5))
    g.axes([360, 366, 372], [], "")
    for v in (1.25, 1.3, 1.35, 1.4, 1.45, 1.5):
        c.segment(g.at(360, v), g.at(372, v), color="#E5E7EB", width=0.5, layer=BACK)
    colours = {"Goldstein": ("#0F766E", "square"), "Bolton": (UNKNOWN, "dot"), "Hatchard": (WRONG, "dot"), "Lee": (INK, "dot")}
    for r in RULER:
        x, v, d = float(r["wavelength_nm"]), float(r["yield_of_iron"]), float(r["doubt"] or 0)
        color, shape = colours[r["who"].split()[0]]
        plot = f if x < 300 else g
        if r["kind"] == "recommended":
            shape, color = "diamond", REF
        x += {("Goldstein", 240): -0.2, ("Bolton", 240): 0.2}.get((r["who"].split()[0], x), 0) if r["kind"] == "measured" else 0.55
        if d:
            plot.bar(x, v - d, v + d, color)
        plot.mark(x, v, color, r=0.12 if shape == "diamond" else 0.09, shape=shape)
    f.text(253.7, 1.25, "1956: 1.25", "right", dx=0.3, color=WRONG)
    f.text(241.2, 1.345, "Goldstein and Rabani", "right", color="#0F766E", dx=0.25)
    f.mark(241.2, 1.345, "#0F766E", shape="square")
    f.text(241.2, 1.32, "Bolton and co-workers", "right", color=UNKNOWN, dx=0.25)
    f.mark(241.2, 1.32, UNKNOWN)
    f.text(241.2, 1.295, "recommended in 2011: 1.39", "right", color=REF, dx=0.25)
    f.mark(241.2, 1.295, REF, r=0.12, shape="diamond")
    c.path([f.at(252.3, 1.255), f.at(252.3, 1.375)], color=WRONG, width=1.8, arrow="->")
    f.text(252.0, 1.255, "a step of 11 percent", "left", color=WRONG)
    g.text(366, 1.26, "1964: 1.26", "center", dy=0.85)
    words(c, (10.4 + W - 0.3) / 2, 0.4, "far away")


@figure("p9-05-all-results-move-with-it", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Ten pairs of bars. For the reference 1.25 the yields run from 0.05 to 0.90. For the reference 1.39 each is larger by a factor of 1.112, so the largest grows from 0.90 to 1.00.")
def together(c):
    page(c, 2.6)
    old = [0.05, 0.12, 0.20, 0.28, 0.36, 0.45, 0.56, 0.66, 0.78, 0.90]
    new = [v * 1.39 / 1.25 for v in old]
    assert round(new[-1], 2) == 1.00 and new[-1] > 1 and abs(new[5] / new[2] - old[5] / old[2]) < 1e-12
    f = Plot(c, (1.1, 1.0, W - 0.2, 5.35), (0, 10), (0, 1.1))
    f.axes([], [0, 0.25, 0.5, 0.75, 1], "", "yield")
    for k, (a, b) in enumerate(zip(old, new, strict=True)):
        for dx, v, color, fill in ((0.12, a, GREY, "white"), (0.5, b, REF, "#FCD34D")):
            p, q = f.at(k + dx, 0), f.at(k + dx + 0.36, v)
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=fill, color=color, width=1.0)
        f.text(k + 0.68, b, f"{b:.2f}", dy=0.2, size="footnotesize", tick=True)
        f.text(k + 0.49, 0, "ABCDEFGHIJ"[k], dy=-0.3)
    c.path([f.at(0, 1), f.at(10, 1)], color=WRONG, width=1.0, dash="dashed")
    words(c, 6.2, 0.3, "ten invented reactions, all measured against one reference", color=GREY)
    for x, fill, color, t in ((3.4, "white", GREY, "reference 1.25"), (7.3, "#FCD34D", REF, "reference 1.39: each one grows by 11.2 percent")):
        c.polygon([(x - 1.0, 6.0), (x - 0.7, 6.0), (x - 0.7, 6.25), (x - 1.0, 6.25)], fill=fill, color=color, width=0.9)
        words(c, x - 0.55, 6.12, t, "right")


@figure("p9-05-check-old-paper", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="Four notes. A: 0.72 at 254 nm against the iron counter with 1.25. B: 0.72 at 254 nm with a detector. C: 0.40 at 366 nm against the iron counter with 1.26. D: 0.95 at 254 nm against "
            "the iron counter with 1.25, for a first step that can happen once for each photon.")
def old_paper(c):
    page(c, 2.15)
    half = W / 2
    note(c, 0.1, 2.85, half - 0.1, 5.35, "A", ["Light of 254 nm.", "Photons counted with iron(II),", "1.25 for each photon.", bold("Yield: 0.72")])
    note(c, half + 0.1, 2.85, W - 0.1, 5.35, "B", ["Light of 254 nm.", "Photons counted with a detector", "from a national institute.", bold("Yield: 0.72")])
    note(c, 0.1, 0.15, half - 0.1, 2.65, "C", ["Light of 366 nm.", "Photons counted with iron(II),", "1.26 for each photon.", bold("Yield: 0.40")])
    note(c, half + 0.1, 0.15, W - 0.1, 2.65, "D", ["Light of 254 nm. A bond breaks,", "once for each photon at most.", "Counted with iron(II), 1.25.", bold("Yield: 0.95")])
