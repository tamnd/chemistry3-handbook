"""P9, Chapter 5: the light that is lost on its way, and yields above one."""

from _p9_05 import (
    BACK,
    FILL,
    FULL,
    GLASS,
    GREY,
    INK,
    LIGHT,
    MARK,
    REACT,
    REF,
    UNKNOWN,
    WRONG,
    Plot,
    W,
    bold,
    card,
    figure,
    lines,
    math,
    molecule,
    np,
    page,
    ray,
    stream,
    taken,
    tint,
    words,
)


def cell(c, x0, y0, x1, y1, liquid="#EDE9FE", wall=0.22):
    """A cell from the side: two walls of quartz with a liquid between them."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=liquid, color=None, layer=BACK)
    for a, b in ((x0 - wall, x0), (x1, x1 + wall)):
        c.polygon([(a, y0 - 0.2), (b, y0 - 0.2), (b, y1 + 0.3), (a, y1 + 0.3)], fill=tint(GLASS, 0.7), color=GLASS, width=1.0, layer=FILL)
    c.segment((x0, y0), (x1, y0), color=GLASS, width=1.2)
    c.segment((x0, y1), (x1, y1), color=GREY, width=0.7)


@figure("p9-05-where-light-gets-lost", size=(FULL, 2.6), aspect="auto", kind="apparatus",
        alt="A cell from the side. A wide violet stream comes from the left and gets thinner. Thin arrows lead back from both faces, one goes on behind the cell, one ends at an orange disc. The rest ends "
            "at violet discs.")
def lost(c):
    page(c, 2.6)
    x0, x1, y = 4.6, 9.2, 3.55
    cell(c, x0, 2.0, x1, 5.1)
    stream(c, [(0.2, y), (x0 - 0.22, y)], [1.3, 1.3])
    u = np.linspace(0, 1, 30)
    stream(c, [(x0 + (x1 - x0) * t, y) for t in u], [1.2 * 10 ** (-0.75 * t) for t in u])
    ray(c, (x1 + 0.22, y), (12.3, y), width=2.2)
    words(c, 2.1, y, "from the lamp")
    words(c, 11.0, y + 0.35, "passes through", color=LIGHT)
    ray(c, (x0 - 0.25, y + 0.75), (2.7, 5.2), width=1.4)
    words(c, 2.6, 5.5, "thrown back at the front", color=LIGHT)
    ray(c, (x1 - 0.05, y + 0.2), (x1 - 1.6, y + 1.25), width=1.0)
    c.segment((x1 - 0.6, y + 0.58), (10.0, 5.5), color=GREY, width=0.7)
    words(c, 11.2, 5.75, "thrown back at the rear", color=LIGHT)
    for a, b in ((5.3, 0.25), (6.0, -0.2), (6.8, 0.1), (5.6, -0.35), (7.6, -0.1)):
        molecule(c, x0 + a - 4.6, y + b, "excited", 0.12)
    p = (8.2, y - 0.25)
    c.polygon([(p[0] - 0.16, p[1] - 0.14), (p[0] + 0.16, p[1] - 0.14), (p[0], p[1] + 0.17)], fill="#FDBA74", color="#C2410C", width=1.0, layer=MARK)
    c.segment((p[0] + 0.1, p[1] - 0.15), (9.65, 1.95), color=GREY, width=0.7)
    lines(c, 11.55, 1.72, ["taken by something else:", "the product, or dirt"], color="#C2410C")
    c.segment((6.0, y - 0.4), (5.0, 1.35), color=GREY, width=0.7)
    words(c, 4.6, 1.05, bold("taken by your substance"), color=LIGHT)
    words(c, 4.6, 0.55, "only these photons stand under the line", color=INK)


@figure("p9-05-product-takes-the-light", size=(FULL * 0.95, 2.6), aspect="auto", kind="graph",
        alt="A falling curve that starts at 0.50 and goes through 0.45, 0.36 and 0.28 for the shares 0.1, 0.3 and 0.5. A dashed level line at 0.50 is the yield of the molecule.")
def product(c):
    wide = 0.95 * W
    c.view(0, wide, 0, 6.6)
    f = Plot(c, (1.3, 1.2, wide - 0.3, 5.75), (0, 0.8), (0, 0.6))
    f.axes([0, 0.2, 0.4, 0.6, 0.8], [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], "share of the substance that has reacted", "yield")

    def seen(x):
        return 0.5 * x / (x + 2 * (-x - np.log(1 - x)))

    # a second way: count the photons step by step
    for x in (0.1, 0.3, 0.5):
        s = np.linspace(0, x, 20001)
        need = np.trapezoid((1 - s + 2 * s) / (1 - s), s) / 0.5
        assert abs(x / need - seen(x)) < 1e-6
    assert [round(float(seen(x)), 2) for x in (0.1, 0.3, 0.5)] == [0.45, 0.36, 0.28]
    x = np.linspace(0.001, 0.78, 200)
    f.curve([0, 0.8], [0.5, 0.5], REACT, 1.6, "dashed")
    f.curve(x, seen(x), LIGHT, 2.0)
    for v in (0.1, 0.3, 0.5):
        c.circle(f.at(v, seen(v)), 0.08, fill="white", color=LIGHT, width=1.3, layer=MARK)
        f.text(v, seen(v), f"{seen(v):.2f}", "left", dx=-0.02, dy=-0.27)
    f.text(0.79, 0.5, "the yield of the molecule: 0.50", "left", dy=0.25, color=REACT)
    f.text(0.06, 0.22, "the yield that you would report", "right", color=LIGHT)
    f.text(0.06, 0.05, "model", "right", color=GREY)


@figure("p9-05-check-correct-for-light", size=(FULL, 2.4), aspect="auto", kind="apparatus",
        alt="A cell with a pale liquid. 5.00 micromoles of photons come to the front face, 4.45 percent are thrown back. The liquid has the absorbance 0.20. A label says 0.90 micromoles of product.")
def correct(c):
    page(c, 2.4)
    arrives = 5.00 * (1 - 0.0445)
    used = arrives * float(taken(0.20))
    assert round(0.90 / used, 2) == 0.51
    x0, x1, y = 5.3, 8.3, 3.5
    cell(c, x0, 2.2, x1, 4.9)
    ray(c, (0.5, y), (x0 - 0.3, y), width=5.0)
    ray(c, (x0 - 0.3, y + 0.35), (3.0, 5.0), width=1.3)
    ray(c, (x1 + 0.3, y), (W - 0.4, y), width=3.0)
    lines(c, 2.4, y - 0.42, [r"5.00 µmol of photons", "of 365 nm"])
    words(c, 2.9, 5.35, "4.45 percent are thrown back", color=LIGHT)
    words(c, (x0 + x1) / 2, 4.45, bold("absorbance 0.20"))
    words(c, (x0 + x1) / 2, 2.6, r"0.90 µmol of product", color=REACT)
    words(c, 10.8, y - 0.42, "how many pass?", color=LIGHT)
    words(c, W / 2, 1.1, bold("How many photons did the liquid take, and what is the yield?"))
    words(c, W / 2, 0.55, "invented numbers", color=GREY)


@figure("p9-05-one-photon-long-chain", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="A violet arrow meets a molecule, which breaks into two green carriers. From each carrier a row of curved plain arrows runs from carrier to carrier, and at each step a square of product falls "
            "out. Only the first arrow is violet.")
def chain(c):
    page(c, 2.5)
    y = 3.6
    ray(c, (0.2, y), (1.25, y), width=3.0)
    words(c, 0.75, y + 0.4, "one photon", color=LIGHT)
    for dx in (-0.17, 0.17):
        c.circle((1.75 + dx, y), 0.24, fill="#E5E7EB", color=INK, width=1.1, layer=MARK)
    xs = [3.3 + 1.75 * k for k in range(5)]
    for s in (1, -1):
        v = y + 1.25 * s
        c.path([(2.2, y + 0.15 * s), (3.0, v - 0.18 * s)], color=INK, width=1.4, arrow="->")
        for k, x in enumerate(xs):
            c.circle((x, v), 0.23, fill=tint(REACT, 0.55), color=REACT, width=1.3, layer=MARK)
            c.circle((x, v), 0.05, fill=INK, color=INK, layer=MARK)
            last = k == len(xs) - 1
            end = x + (1.3 if last else 1.42)
            c.path([(x + 0.32, v), (end, v)], color=INK, width=1.4, arrow="->", dash="dashed" if last else "solid")
            m = x + 0.85
            c.path([(m, v + 0.08 * s), (m, v + 0.62 * s)], color=REACT, width=1.0, arrow="->")
            c.polygon([(m - 0.15, v + 0.68 * s), (m + 0.15, v + 0.68 * s), (m + 0.15, v + 0.98 * s), (m - 0.15, v + 0.98 * s)], fill=tint(REF, 0.4), color=REF, width=1.0, layer=MARK)
        words(c, W - 0.1, v, "and so on", "left")
    words(c, 7.4, y + 0.22, "each step hands the free electron on and makes one product,")
    words(c, 7.4, y - 0.22, "in the dark as well as in the light")
    words(c, 1.75, 2.9, "breaks")
    c.circle((3.6, 0.42), 0.2, fill=tint(REACT, 0.55), color=REACT, width=1.3)
    c.circle((3.6, 0.42), 0.05, fill=INK, color=INK, layer=MARK)
    words(c, 3.95, 0.42, "a carrier", "right")
    c.polygon([(6.4, 0.27), (6.7, 0.27), (6.7, 0.57), (6.4, 0.57)], fill=tint(REF, 0.4), color=REF, width=1.0)
    words(c, 6.9, 0.42, "a molecule of product", "right")


@figure("p9-05-error-more-light-higher-yield", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two plots of product against photons in a second. On the left a straight line through zero with rings at 1, 4 and 9 photons. On the right a curve that bends down with rings at 10, 20 and 30; "
            "the lines from zero to the rings get flatter.")
def more(c):
    page(c, 2.6)
    for x0, title, law, top, ticks, color, name in ((0.9, "each photon for itself", lambda p: 0.6 * p, 6, [0, 2, 4, 6], UNKNOWN, "0.60 each time"),
                                                    (7.6, "chains that end in pairs", lambda p: 10 * math.sqrt(p), 34, [0, 10, 20, 30], REACT, "")):
        f = Plot(c, (x0, 1.2, x0 + 5.6, 5.3), (0, 10), (0, top))
        f.axes([0, 1, 4, 9], ticks, "photons taken in a second", "product")
        words(c, x0 + 2.9, 6.3, bold(title), color=color)
        x = np.linspace(0, 10, 200)
        f.curve(x, [law(v) for v in x], color, 1.9)
        for p in (1, 4, 9):
            if not name:
                c.path([f.at(0, 0), f.at(p, law(p))], color=GREY, width=1.0, dash="dashed")
            f.mark(p, law(p), color, full=False)
        if name:
            f.text(7.2, 1.75, "the yield is the slope:", "center")
            f.text(7.2, 1.15, name, "center")
        else:
            assert [round(law(p) / p, 1) for p in (1, 4, 9)] == [10, 5, 3.3]
            f.text(0.15, 17.5, "yield 10", "right")
            f.text(4, law(4), "yield 5", "center", dx=-0.1, dy=0.4)
            f.text(9, law(9), "yield 3.3", "center", dx=-0.2, dy=0.35)
    words(c, W / 2, 0.02 + 0.12, "invented", color=GREY, size="footnotesize", tick=True)


POWERS = [(1e6, "hydrogen with chlorine", "a chain"), (1.42, "methyl from acetone, 248 nm", ""), (1.39, "iron(II) at 254 nm", ""), (1.11, "halves of hydrogen peroxide", ""),
          (0.90, "glow of fluorescein", ""), (0.546, "glow of quinine", ""), (0.0494, "acetyl from acetone, 327.5 nm", ""), (9.6e-5, "a brown droplet bleaches", "")]


@figure("p9-05-ten-powers-of-yield", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="An axis from a hundred thousandth to a million. From below: a brown droplet bleaches 0.000096, acetyl from acetone at 327.5 nm 0.05, the glow of quinine 0.546, the glow of fluorescein 0.90, halves of "
            "hydrogen peroxide 1.11, iron 1.39, methyl from acetone 1.42, hydrogen with chlorine a million.")
def powers(c):
    page(c, 2.75)
    names = {1e-5: "0.00001", 1e-4: "0.0001", 1e-3: "0.001", 0.01: "0.01", 0.1: "0.1", 1: "1", 10: "10", 100: "100", 1000: "1000", 1e4: "10,000", 1e5: "100,000", 1e6: "a million"}
    f = Plot(c, (0.5, 0.95, W - 0.75, 6.75), (1e-5, 1e6), (0, 8.4), log=(True, False))
    f.axes(list(names), [], "", "", fx=lambda v: names[v])
    words(c, W / 2, 0.22, "yield: events for each photon that is taken")
    c.path([f.at(1, 0), f.at(1, 8.4)], color=WRONG, width=1.2, dash="dashed", layer=BACK)
    f.text(1, 8.1, "one for each photon", "left", dx=-0.12, color=WRONG)
    for k, (v, name, _) in enumerate(POWERS):
        y = 7.35 - k * 0.97
        color = REACT if v > 1 else UNKNOWN
        f.curve([1e-5, v], [y, y], "#D1D5DB", 0.7)
        f.mark(v, y, color)
        left = v > 1e5
        what = {1e6: "about 1,000,000", 0.0494: "0.05", 9.6e-5: "0.000096"}.get(v, f"{v:g}" if v != 0.9 else "0.90")
        f.text(v, y, f"{name}: {what}", "left" if left else "right", dx=-0.2 if left else 0.2, halo=True)


@figure("p9-05-summary-state-it-in-full", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Six cards in a row that together make one sentence: the event, the number with its doubt, for each photon that is absorbed, at 254 nm, against iron(II) with 1.39, and the light when it is a chain.")
def full(c):
    page(c, 2.1)
    words(c, W / 2, 5.0, bold("A yield that somebody can use in fifty years"))
    parts = [("the event", ["molecules", "of P formed"], REACT), ("the number", [r"0.80 $\pm$ 0.03"], INK), ("the photons", ["for each one", "absorbed"], UNKNOWN), ("the wavelength", ["at 254 nm"], LIGHT),
             ("the reference", ["against iron(II)", "with 1.39"], REF)]
    wide = (W - 0.2) / 5
    for k, (name, texts, color) in enumerate(parts):
        x = 0.1 + (k + 0.5) * wide
        card(c, x - wide / 2 + 0.07, 2.35, x + wide / 2 - 0.07, 4.55, color, 0.92)
        words(c, x, 4.2, bold(name), color=color)
        lines(c, x, 3.15 + 0.22 * (len(texts) - 1), texts)
    words(c, W / 2, 1.75, "and for a chain: how strong the light was", color=GREY)
    card(c, 1.0, 0.25, W - 1.0, 1.3, GREY, 0.96)
    lines(c, W / 2, 1.0, ["If the reference moves, multiply by the new value and divide by the old one.", "If the reference is not named, nothing can be repaired."])
