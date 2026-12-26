"""A3, Chapter 3, Section 5: which box sets the limit, the dirty blank, and whether a limit is low enough."""

from _a3_03 import (
    ANALYTE,
    DISTURB,
    FULL,
    GREY,
    INK,
    SHORT,
    Plot,
    Z,
    figure,
    hatch,
    math,
    model,
    np,
    page,
    rect,
    table,
    tint,
    words,
)


@figure("a3-03-which-box-sets-it", size=(FULL, 2.9), kind="graph",
        alt="The detection limit against the light in electrons, both with steps of ten. The curve falls steeply from 3300 at a hundred electrons, bends at ten thousand and falls half as steeply, and then runs level at 3.3 above ten million. The three parts are called electronics, count of the light, and lamp.")
def box(c):
    page(c, FULL, 2.9)

    def limit(n, r=100.0, f=1e-3, a=1e-3):
        return 2 * Z * np.sqrt(r**2 + n + (f * n) ** 2) / (a * n)

    assert [float(f"{limit(10.0**k):.3g}") for k in range(2, 9)] == [3310, 345, 46.6, 11.4, 4.66, 3.45, 3.31]
    p = Plot(c, (1.6, 1.25, 12.8, 6.1), (1e2, 1e8), (1, 1e4), logx=True, logy=True)
    for a, b, ink, k in ((1e2, 1e4, GREY, 0.88), (1e4, 1e6, ANALYTE, 0.92), (1e6, 1e8, DISTURB, 0.88)):
        p.room(a, b, ink, k)
    p.axes([10.0**k for k in range(2, 9)], [10.0**k for k in range(5)], "light, electrons in one reading", "detection limit")
    n = np.logspace(2, 8, 200)
    p.points(n, limit(n), INK, 2.4)
    for x, said, ink in ((1e3, "electronics", INK), (1e5, "count of the light", ANALYTE), (1e7, "lamp", DISTURB)):
        p.text(x, 4500, said, ink)
    p.text(1.3e3, 900, "10 times lower", pos="right")
    p.text(8e4, 40, "3.2 times lower", pos="right")
    p.text(1e7, 9, "nothing gained")
    words(c, 7.2, 7.0, "what ten times the light gives", "mutedtext")
    model(c, 13.3, 7.0)


@figure("a3-03-dirty-blank", size=(FULL, 2.8), kind="graph",
        alt="Four bars, each with a blue part for the instrument and a hatched orange part for the iron in the blank. As it is: 4 and 9, limit 11.9 micrograms in a litre. A quieter instrument: 1 and 9, limit 10.4. A clean hood: 4 and 1, limit 7.4. No iron in the blank: 4 and nothing, limit 6.6.")
def dirty(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.3, 1.3, 13.2, 5.8), (0, 4), (0, 16.5))
    p.axes((), (0, 4, 8, 12, 16), "", "squares of the scatter added")
    for k, (own, iron, want, name) in enumerate(((2, 3, "11.9", ("as it is",)), (1, 3, "10.4", ("quieter", "instrument")), (2, 1, "7.4", ("clean hood",)), (2, 0, "6.6", ("no iron in", "the blank")))):
        assert f"{2 * Z * math.hypot(own, iron):.1f}" == want
        (x0, y0), (x1, y1) = p.at(k + 0.22, 0), p.at(k + 0.78, own**2)
        rect(c, x0, y0, x1, y1, tint(ANALYTE, 0.7), ANALYTE, 0.8)
        if iron:
            hatch(c, x0, y1, x1, p.v(own**2 + iron**2))
        words(c, (x0 + x1) / 2, p.v(own**2 + iron**2) + 0.35, rf"\textbf{{{want}}} {SHORT}")
        for j, said in enumerate(name):
            words(c, (x0 + x1) / 2, 0.92 - 0.45 * j, said)
    rect(c, 8.7, 5.55, 9.1, 5.85, tint(DISTURB, 0.72), DISTURB, 0.8)
    words(c, 9.3, 5.7, "iron in the blank", DISTURB, pos="right")
    rect(c, 8.7, 5.0, 9.1, 5.3, tint(ANALYTE, 0.7), ANALYTE, 0.8)
    words(c, 9.3, 5.15, "instrument", ANALYTE, pos="right")
    model(c, 13.3, 6.6)


@figure("a3-03-check-what-helps", size=(FULL, 2.2), kind="graph",
        alt="Three bars A, B and C, each cut into three parts. A: dirt in the blank 80 percent, count of the light 12, lamp 8. B: dirt 6, count of the light 84, lamp 10. C: dirt 7, count of the light 13, lamp that wanders 80.")
def helps(c):
    page(c, FULL, 2.2)
    kinds = (("dirt in the blank", DISTURB), ("count of the light", ANALYTE), ("wandering lamp", GREY))
    for k, (name, parts) in enumerate((("A", (80, 12, 8)), ("B", (6, 84, 10)), ("C", (7, 13, 80)))):
        assert sum(parts) == 100
        x, y = 1.0, 3.95 - 1.15 * k
        words(c, 0.45, y + 0.38, rf"\textbf{{{name}}}")
        for j, ((_, ink), v) in enumerate(zip(kinds, parts, strict=True)):
            w = 12.2 * v / 100
            if j == 0:
                hatch(c, x, y, x + w, y + 0.76)
            else:
                rect(c, x, y, x + w, y + 0.76, tint(ink, 0.6 if j == 1 else 0.82), ink, 0.8)
            x += w
    for x, (said, ink) in zip((1.0, 5.4, 9.8), kinds, strict=True):
        if ink == DISTURB:
            hatch(c, x, 0.6, x + 0.45, 0.95)
        else:
            rect(c, x, 0.6, x + 0.45, 0.95, tint(ink, 0.6 if ink == ANALYTE else 0.82), ink, 0.8)
        words(c, x + 0.62, 0.78, said, pos="right")
    model(c, 13.3, 5.2)


@figure("a3-03-limit-against-need", size=(FULL, 2.7), kind="graph",
        alt="Three rows on a scale with steps of ten from 0.1 to 10000 micrograms in a litre. Manganese: limit of the instrument 1.4, of the whole method 1, guide value 50. Iron: 6.2, 30 and 300. Copper: 5.4, 3 and 1000.")
def need(c):
    page(c, FULL, 2.7)
    own = {r["element"]: (float(r["instrument_ug_per_L"]), 1000 * float(r["method_mg_per_L"])) for r in table("method-200-7/extract/limits.csv")}
    ask = {r["element"]: 1000 * float(r["guide_mg_per_L"]) for r in table("epa-secondary/extract/guide.csv")}
    assert own["Fe"] == (6.2, 30.0) and own["Mn"] == (1.4, 1.0) and own["Cu"] == (5.4, 3.0) and (ask["Mn"], ask["Fe"], ask["Cu"]) == (50, 300, 1000)
    p = Plot(c, (2.7, 1.25, 13.0, 5.3), (0.1, 1e4), (0, 3), logx=True)
    p.axes([10.0**k for k in range(-1, 5)], (), f"amount, {SHORT}", "", fx=lambda v: "0.1" if v < 1 else f"{v:,.0f}", left=False)
    for k in range(-1, 5):
        p.upright(10.0**k, color=tint(GREY, 0.75), width=0.4, dash="solid")
    for y, name, symbol in ((2.5, "manganese", "Mn"), (1.5, "iron", "Fe"), (0.5, "copper", "Cu")):
        v = p.v(y)
        words(c, 0.3, v, name, pos="right")
        a, b = min(own[symbol]), ask[symbol]
        c.segment((p.u(a), v), (p.u(b), v), color=tint(GREY, 0.4), width=1.0)
        c.point(p.at(own[symbol][0], y), color=ANALYTE, r=4.0, hollow=True)
        c.point(p.at(own[symbol][1], y), color=ANALYTE, r=4.0)
        c.segment((p.u(b), v - 0.36), (p.u(b), v + 0.36), color=DISTURB, width=3.4)
    c.point((0.5, 6.35), color=ANALYTE, r=4.0, hollow=True)
    words(c, 0.75, 6.35, "limit of the instrument", pos="right")
    c.point((5.35, 6.35), color=ANALYTE, r=4.0)
    words(c, 5.6, 6.35, "of the whole method", pos="right")
    c.segment((9.8, 6.05), (9.8, 6.65), color=DISTURB, width=3.4)
    words(c, 10.05, 6.35, "guide value", pos="right")
