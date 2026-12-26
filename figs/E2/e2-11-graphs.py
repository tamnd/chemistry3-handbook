"""E2, Chapter 11: the graphs. Bonds, the chain of the marsh, malaria and eagles, the insecticides, the PFAS in the blood, and the plastic."""

from _e2_11 import (
    BACK,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    RONNEBY,
    SOIL,
    STUFF,
    WATER,
    Ladder,
    Plot,
    figure,
    left,
    math,
    np,
    page,
    room,
    rows,
    ten,
    tint,
    words,
)

KCAL = {"C--F": 116, "H--C": 99, "C--O": 85.5, "C--C": 83, "C--Cl": 81}          # the table of bondenergies2026


@figure("e2-11-bonds-by-strength", size=(FULL, 2.4), kind="graph",
        alt="Five bars for the energy of single bonds in kilojoules per mole. Carbon and fluorine 485, hydrogen and carbon 414, carbon and oxygen 358, carbon and carbon 347, carbon and chlorine 339.")
def bonds(c):
    page(c, FULL, 2.4)
    at = lambda v: 2.0 + v / 500 * 10.0
    for k in range(0, 501, 100):
        c.segment((at(k), 1.0), (at(k), 5.6), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, at(k), 0.72, str(k), size=FINE)
    words(c, 7.0, 0.25, "energy to break one mole of bonds, in kJ", size=FINE)
    for k, (name, v) in enumerate(KCAL.items()):
        e, y = round(4.184 * v), 5.15 - 0.92 * k
        assert e == (485, 414, 358, 347, 339)[k]
        ink = STUFF if k == 0 else GREY
        c.polygon([(at(0), y - 0.28), (at(e), y - 0.28), (at(e), y + 0.28), (at(0), y + 0.28)], fill=tint(ink, 0.45), color=ink, width=0.9, layer=FILL)
        words(c, at(0) - 0.2, y, name, pos="left")
        words(c, at(e) + 0.15, y, str(e), ink, pos="right")
    c.segment((at(0), 1.0), (at(0), 5.6), color=INK, width=0.9)


@figure("e2-11-chain-ladder", size=(FULL, 2.7), kind="graph",
        alt="A scale of powers of ten from 0.01 to 100 parts in a million. A filled dot for the plankton at 0.04 and one for the gull at 75. A line rises between them by four equal steps, with three open rings at 0.26, 1.7 and 11. Each step is marked times 6.6.")
def chain(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.9, 0.95, 12.9, 6.1), (-0.4, 4.6), (-2, 2.4))
    p.axes(yticks=range(-2, 3), ylabel="DDT and its products, parts in a million", fy=lambda v: {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100"}[round(v)])
    step = (75 / 0.04) ** 0.25
    assert f"{step:.1f}" == "6.6"
    ys = [math.log10(0.04 * step**k) for k in range(5)]
    p.points(range(5), ys, COMPUTED, 1.4)
    p.dots([1, 2, 3], ys[1:4], 2.6, COMPUTED, hollow=True)
    p.dots([0, 4], [ys[0], ys[4]], 3.0, INK)
    for k in range(4):
        p.text(k + 0.42, (ys[k] + ys[k + 1]) / 2 + 0.32, r"$\times$ 6.6", COMPUTED, pos="left", size=FINE)
    for k, said in ((0, "plankton, 0.04"), (4, "gull, 75")):
        p.text(k + (0.12 if k == 0 else -0.12), ys[k] + (-0.12 if k == 0 else 0.22), said, INK, pos="right" if k == 0 else "left")
    for k in range(5):
        words(c, p.at(k, 0)[0], 0.55, "the first" if k == 0 else "the last" if k == 4 else f"step {k}", size=FINE)


@figure("e2-11-check-chain", size=(FULL, 2.5), kind="graph",
        alt="Two lines over four kinds of living things, on a scale of powers of ten. P rises: water plants 0.02, snails 0.1, small fish 0.5, large fish 2.5. Q falls: 0.5, 0.4, 0.3, 0.2.")
def check_chain(c):
    page(c, FULL, 2.5)
    p = Plot(c, (1.9, 0.95, 12.9, 5.6), (-0.3, 3.5), (-2, 1))
    p.axes(yticks=range(-2, 2), ylabel="amount in the body, in mg/kg", fy=lambda v: {-2: "0.01", -1: "0.1", 0: "1", 1: "10"}[round(v)])
    for name, ys, ink, up in (("P", (0.02, 0.1, 0.5, 2.5), STUFF, 1), ("Q", (0.5, 0.4, 0.3, 0.2), WATER, -1)):
        logs = [math.log10(v) for v in ys]
        p.points(range(4), logs, ink, 1.3, "solid" if name == "P" else "dashed")
        p.dots(range(4), logs, 2.6, ink, hollow=True)
        for k, v in enumerate(ys):
            above = {"P": (1, -1, 1, 1), "Q": (1, 1, -1, -1)}[name][k]
            p.text(k, logs[k] + 0.27 * above, f"{v:g}", ink, size=FINE)
        p.text(3.18, logs[3], rf"\textbf{{{name}}}", ink)
    for k, said in enumerate(("water plants", "snails", "small fish", "large fish")):
        words(c, p.at(k, 0)[0], 0.55, said, size=FINE)


@figure("e2-11-ddt-both-sides", size=(FULL, 3.1), kind="graph",
        alt="Left a graph of malaria cases in Sri Lanka in powers of ten: about five million in the epidemic of 1934 and 1935, 17 in 1963 and more than 500,000 in 1969. Right two bars for the shells of eagle eggs: 0.591 millimetres before 1947 and 0.539 millimetres from 1977 to 1985.")
def both(c):
    page(c, FULL, 3.1)
    words(c, 3.6, 7.45, r"\textbf{people: cases of malaria in a year}")
    p = Plot(c, (1.2, 1.2, 6.2, 6.6), (1930, 1975), (0, 7.4))
    p.axes(range(1930, 1971, 10), range(8), "year", "", fx="{:.0f}", fy=lambda v: ten(round(v)))
    p.dots([1934.5], [math.log10(5e6)], 2.8, INK, hollow=True)
    p.text(1936, math.log10(5e6) + 0.06, "about 5 million,", pos="right", size=FINE)
    p.text(1936, math.log10(5e6) - 0.5, "estimated", pos="right", size=FINE)
    p.dots([1963, 1969], [math.log10(17), math.log10(5e5)], 2.8, INK)
    p.text(1961.5, math.log10(17), "17", pos="left")
    p.text(1967.5, math.log10(5e5) - 0.35, "over 500,000", pos="left", size=FINE)
    words(c, 10.2, 7.45, r"\textbf{birds: shell of an eagle egg}")
    before, later = 0.591, 0.539
    assert f"{100 * (1 - later / before):.1f}" == "8.8"
    at = lambda v: 1.2 + v / 0.7 * 5.4
    for v in (0, 0.2, 0.4, 0.6):
        c.segment((8.3, at(v)), (12.9, at(v)), color=INK if v == 0 else tint(GREY, 0.7), width=0.8 if v == 0 else 0.5, layer=BACK)
        words(c, 8.15, at(v), f"{v:g}", pos="left", size=FINE)
    words(c, 7.65, 6.75, "mm", pos="center", size=FINE)
    for x, v, said, ink in ((9.6, before, "before 1947", GREY), (11.7, later, "1977 to 1985", STUFF)):
        room(c, x - 0.6, at(0), x + 0.6, at(v), tint(ink, 0.5), ink)
        words(c, x, at(v) + 0.28, f"{v}")
        words(c, x, 0.88, said, size=FINE)
    words(c, 10.65, 0.38, "8.8 percent thinner", STUFF, size=FINE)


@figure("e2-11-eagle-returns", size=(FULL, 2.7), kind="graph",
        alt="Dots for the pairs of bald eagles counted in the 48 states. 417 in 1963, 791 in 1974, 1188 in 1981, then a count in nearly every year up to 4452 in 1994, and 6471 in 2000.")
def eagle(c):
    page(c, FULL, 2.7)
    data = [(int(r["year"]), int(r["pairs"])) for r in rows("E2/eagle-pairs/extract/pairs.csv")]
    assert data[0] == (1963, 417) and data[-1] == (2000, 6471)
    p = Plot(c, (1.9, 1.2, 12.9, 6.1), (1960, 2003), (0, 7000))
    p.axes(range(1960, 2001, 10), range(0, 7001, 1000), "year", "pairs of eagles", fx="{:.0f}", fy="{:.0f}")
    p.upright(1972.95, 0, 5200, STUFF, 0.9)
    p.text(1972.95, 5550, "end of 1972: DDT leaves the fields", STUFF, size=FINE)
    p.dots(*zip(*data, strict=True), 2.6, INK)
    for y, v, dx, pos in ((1963, 417, 0.7, "right"), (1974, 791, 0.7, "right"), (1994, 4452, -0.7, "left"), (2000, 6471, -0.7, "left")):
        p.text(y + dx, v + (150 if pos == "right" else 60), str(v), pos=pos, size=FINE)


@figure("e2-11-what-came-after", size=(FULL, 2.8), kind="graph",
        alt="A scale of time in powers of ten from ten days to 10,000 days. DDT, a bar from 22 days to 17 years, hits the nerve. Malathion, a dot at 17 days, hits an enzyme of the nerves. Permethrin, a bar from 11 to 113 days with a dot at 40, hits the nerve. Imidacloprid, a bar from months to more than a year with an open end, hits a receptor.")
def after(c):
    page(c, FULL, 2.8)
    s = Ladder(c, 2.9, 9.7, 1.25, 1, 4)
    s.axis(1, "half-life in soil, in days", 6.0, plain=True)
    for v, said in ((30.4, "a month"), (365.25, "a year"), (3652.5, "ten years")):
        c.segment((s.x(v), 1.25), (s.x(v), 6.15), color=GREY, width=0.7, dash="dashed", layer=BACK)
        words(c, s.x(v), 6.4, said, GREY, size=FINE)
    for k, (name, lo, hi, mid, target) in enumerate((("DDT", 22, 17 * 365.25, None, "the nerve"), ("malathion", None, None, 17, "an enzyme of the nerves"),
                                                    ("permethrin", 11, 113, 40, "the nerve"), ("imidacloprid", 90, 500, None, "a receptor of the nerves"))):
        y = 5.5 - 1.05 * k
        words(c, 2.6, y, name, STUFF if k == 0 else INK, pos="left")
        words(c, 9.95, y, target, pos="right", size=FINE)
        if lo:
            room(c, s.x(lo), y - 0.17, s.x(hi), y + 0.17, tint(STUFF if k == 0 else GREY, 0.5), None)
        if name == "imidacloprid":
            c.arrow((s.x(hi), y), (s.x(hi) + 0.75, y), color=GREY, width=1.4)
        if mid:
            c.point((s.x(mid), y), color=INK, r=2.8)
    words(c, 9.95, 6.4, "it hits", GREY, pos="right", size=FINE)


@figure("e2-11-after-the-tap-was-clean", size=(FULL, 2.9), kind="graph",
        alt="Three falling curves with bands over 20 years. PFOS begins at 345 nanograms per millilitre and has 45 after ten years. PFHxS begins at 277 and has 75 after ten years, so it crosses above PFOS after about three years. PFOA begins at 17.5 and stays near the bottom.")
def tap(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.7, 1.2, 11.4, 6.6), (0, 20), (0, 360))
    p.axes(range(0, 21, 5), range(0, 351, 50), "years after the first test", "nanograms in one millilitre of blood serum")
    t = np.linspace(0, 20, 201)
    for (name, (c0, half, lo, hi)), ink, dash in zip(RONNEBY.items(), (STUFF, COMPUTED, "#6D28D9"), ("solid", "dashed", "dotted"), strict=True):
        up, down = c0 * left(t, hi), c0 * left(t, lo)
        c.polygon([p.at(a, b) for a, b in zip(t, up, strict=True)] + [p.at(a, b) for a, b in zip(t[::-1], down[::-1], strict=True)], fill=tint(ink, 0.75), color=None, layer=BACK)
        p.points(t, c0 * left(t, half), ink, 1.6, dash)
        p.text(20.3, c0 * left(20, half) + {"PFOS": 5, "PFHxS": 14, "PFOA": -9}[name], name, ink, pos="right")
    a, b = (RONNEBY[k][0] * float(left(10, RONNEBY[k][1])) for k in ("PFOS", "PFHxS"))
    assert (round(a), round(b)) == (45, 75)
    p.upright(10, 0, 150, GREY, 0.8)
    p.dots([10, 10], [a, b], 2.4, INK)
    p.text(10.3, 165, "after ten years: 75 and 45", pos="center", size=FINE)


@figure("e2-11-how-small-is-a-nanogram", size=(FULL, 2.3), kind="graph",
        alt="A scale of mass in powers of ten from a tenth of a nanogram to a hundred milligrams. A glass at the limit holds 0.8 nanograms. A glass from the works of Ronneby held 1600 nanograms. Five litres of blood at 10 nanograms per millilitre hold 50 micrograms. The pool holds 10 milligrams.")
def nano(c):
    page(c, FULL, 2.3)
    s = Ladder(c, 0.7, 12.8, 1.25, -1, 8)
    s.axis(1, "", 4.6)
    for k, said in ((0, "1 nanogram"), (3, "1 microgram"), (6, "1 milligram")):
        words(c, s.x(10.0**k), 0.45, said, GREY, size=FINE)
    for v, y, a, b, pos in ((0.2 * 4.0, 2.2, "a glass at the limit", "0.8 ng", "right"), (0.2 * 8000, 3.7, "a glass from Ronneby", "1600 ng", "left"),
                            (5000 * 10, 2.2, "5 L of blood", "50 \\textmu g", "right"), (2.5e6 * 4.0, 3.7, "a pool at the limit", "10 mg", "center")):
        x = s.x(v)
        c.segment((x, 1.25), (x, y), color=INK, width=0.8)
        c.point((x, y), color=COMPUTED, r=2.8)
        dx = {"right": 0.2, "left": -0.35, "center": 0}[pos]
        up = 0.75 if pos == "center" else 0
        words(c, x + dx, y + 0.2 + up, a, pos=pos, size=FINE)
        words(c, x + dx, y - 0.22 + up, b, COMPUTED, pos=pos, size=FINE)


@figure("e2-11-check-half", size=(FULL, 2.6), kind="graph",
        alt="Two falling curves over 16 years. R begins at 100, has 50 after 4 years, 25 after 8 and 12.5 after 12. S begins at 40 and has 20 after 12 years. The curves cross after about 8 years.")
def check_half(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.7, 1.2, 12.3, 5.8), (0, 16), (0, 105))
    p.axes(range(0, 17, 2), range(0, 101, 10), "years after the source was shut", "nanograms in one millilitre of blood")
    for v in range(10, 101, 10):
        p.level(v, color=tint(GREY, 0.75), width=0.4, dash="solid")
    for v in range(2, 17, 2):
        p.upright(v, 0, 100, tint(GREY, 0.75), 0.4, "solid")
    for name, c0, half, ink, dash in (("R", 100, 4, STUFF, "solid"), ("S", 40, 12, COMPUTED, "dashed")):
        p.curve(lambda t, a=c0, h=half: a * left(t, h), color=ink, width=1.7, dash=dash)
        p.text(16.25, c0 * float(left(16, half)), rf"\textbf{{{name}}}", ink, pos="right")


@figure("e2-11-plastic-made-and-gone", size=(FULL, 2.3), kind="graph",
        alt="A long bar for 6300 million tonnes of plastic waste. The largest part, 79 percent, about 4900, lies in landfills and in nature. 12 percent, about 800, were burnt. 9 percent, about 600, were recycled.")
def made(c):
    page(c, FULL, 2.3)
    assert 9 + 12 + 79 == 100
    x = 0.5
    for part, name, amount, ink in ((79, "in landfills and in nature", "4900", SOIL), (12, "burnt", "800", STUFF), (9, "recycled", "600", LIFE)):
        w = 12.5 * part / 100
        room(c, x, 1.9, x + w, 3.5, tint(ink, 0.5), ink)
        words(c, x + w / 2, 2.7, rf"{part}\,\%")
        words(c, x + w / 2, 1.5, amount, size=FINE)
        words(c, x + w / 2 + (0.0 if part != 12 else -0.1), 3.85, name, ink, size=FINE)
        x += w
    c.segment((0.5, 4.75), (13.0, 4.75), color=INK, width=0.9)
    for u in (0.5, 13.0):
        c.segment((u, 4.6), (u, 4.9), color=INK, width=0.9)
    words(c, 6.75, 5.15, "all plastic waste from 1950 to 2015: 6300 million tonnes")
    words(c, 6.75, 0.75, "in millions of tonnes; the 4900 may be 4500 to 5200, says the study", GREY, size=FINE)
