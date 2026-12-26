"""A3, Chapter 13, Section 4 and two problems: seven switches, the plan with eight runs, its effects, and the 42 tests of a paper."""

from _a3_13 import (
    ANALYTE,
    CHECK,
    DISTURB,
    FULL,
    GREY,
    INK,
    NARROW,
    PLAN,
    RESULTS,
    ROOT,
    SWITCH,
    TEA,
    WRONG,
    Plot,
    csv,
    effect,
    figure,
    math,
    mean,
    model,
    page,
    rect,
    sign,
    switch,
    tint,
    words,
)

LEFT, STEP = 5.6, 0.96                    # where the runs begin, and the width of one run


def runs(c, top, h, head=True):
    """The numbers of the eight runs over their columns. Gives the middles of the columns."""
    xs = [LEFT + STEP * (j + 0.5) for j in range(8)]
    if head:
        words(c, LEFT - 0.25, top - h / 2, "run", GREY, pos="left")
        for j, x in enumerate(xs):
            words(c, x, top - h / 2, str(j + 1), GREY)
    return xs


@figure("a3-13-one-at-a-time", size=(FULL, 2.7), kind="drawing",
        alt="Seven rows for seven switches: share of methanol, warmth of the column, flow, wavelength, another column, age of the standard, filter. Eight columns for eight runs. In run 1 all switches stand at the left, in the usual position. In each of the runs 2 to 8 one switch stands at the right, the first in run 2, the second in run 3, and so on down a slanted line.")
def single(c):
    page(c, FULL, 2.7)
    h, top = 0.72, 6.6
    xs = runs(c, top, h)
    for i, (k, name) in enumerate(SWITCH.items()):
        y = top - h * (i + 1.5)
        words(c, 0.2, y, rf"\textbf{{{k}}}", pos="right")
        words(c, 0.75, y, name, pos="right")
        for j, x in enumerate(xs):
            changed = j == i + 1
            switch(c, x, y, not changed, WRONG if changed else GREY)
    switch(c, 3.2, 0.4, True, GREY)
    words(c, 3.7, 0.4, "usual", pos="right")
    switch(c, 7.2, 0.4, False, WRONG)
    words(c, 7.7, 0.4, "changed", pos="right")


def plan(c, high, names, results, form, note=None):
    """The plan with plus and minus, and the results in the last line. high is the height of the page in inches."""
    page(c, FULL, high)
    h = 0.62
    top = 2.54 * high - 0.15
    xs = runs(c, top, h)
    c.segment((0.2, top - h), (LEFT + 8 * STEP, top - h), color=INK, width=0.9)
    for i, (k, name) in enumerate(names.items()):
        y = top - h * (i + 1.5)
        words(c, 0.2, y, rf"\textbf{{{k}}}", pos="right")
        words(c, 0.75, y, name, pos="right")
        for j, x in enumerate(xs):
            on = sign(k, j) > 0
            if not on:
                rect(c, x - STEP / 2 + 0.04, y - h / 2 + 0.03, x + STEP / 2 - 0.04, y + h / 2 - 0.03, tint(DISTURB, 0.8), layer=0)
            words(c, x, y, "$+$" if on else "$-$", INK if on else DISTURB)
    y = top - h * 8.5
    c.segment((0.2, y + h / 2), (LEFT + 8 * STEP, y + h / 2), color=INK, width=0.9)
    words(c, 0.2, y, r"\textbf{result, mg/L}", ANALYTE, pos="right")
    for x, r in zip(xs, results, strict=True):
        words(c, x, y, form.format(r), ANALYTE)
    words(c, 0.2, y - 0.68, note or "plus: usual, minus: changed", "mutedtext", pos="right")
    model(c, 13.3, y - 0.68)


ROWS = ("A: plus in the runs 1 to 4. B: 1, 2, 5, 6. C: 1, 3, 5, 7. D: 1, 2, 7, 8. E: 1, 3, 6, 8. F: 1, 4, 5, 8. G: 1, 4, 6, 7. The other four runs have a minus.")


@figure("a3-13-eight-runs", size=(FULL, 2.65), kind="graph",
        alt="A table with seven switches and eight runs, a plus or a minus in each field. " + ROWS + " The results are 99.1, 96.3, 97.4, 100.3, 96.0, 99.9, 101.2 and 97.4 milligrams in a litre.")
def eight(c):
    for k, v in PLAN.items():
        assert v.count("+") == 4
        assert all(k == q or sum(a == b for a, b in zip(v, w, strict=True)) == 4 for q, w in PLAN.items())
    plan(c, 2.65, SWITCH, RESULTS, "{:.1f}")


@figure("a3-13-check-find-the-effect", size=(FULL, 2.65), kind="graph",
        alt="The same plan with seven switches and eight runs. " + ROWS + " The results of the other method are 52, 48, 51, 47, 52, 49, 51 and 48 milligrams in a litre.")
def check(c):
    plan(c, 2.65, SWITCH, CHECK, "{}")


TEA_SWITCH = {"A": "share of methanol", "B": "warmth of the column", "C": "flow", "D": "wavelength", "E": "kind of cup", "F": "age of the standard", "G": "time of shaking"}


@figure("a3-13-problem-eight-runs", size=(FULL, 2.65), kind="graph",
        alt="The plan with eight runs for a method for tea. The switches are share of methanol, warmth of the column, flow, wavelength, kind of cup, age of the standard and time of shaking. " + ROWS + " The results are 48.9, 51.2, 50.6, 48.3, 49.5, 46.3, 46.8 and 50.4 milligrams in a litre.")
def problem(c):
    plan(c, 2.65, TEA_SWITCH, TEA, "{:.1f}", "plus: usual, minus: changed; for G the changed time is longer")


@figure("a3-13-four-against-four", size=(FULL, 2.7), kind="graph",
        alt="Eight results against the number of the run, from 95 to 102. The runs 1, 4, 6 and 7 with the usual filter are full dots at 99.1, 100.3, 99.9 and 101.2, with their mean as a line at 100.1. The runs 2, 3, 5 and 8 with the other filter are open dots at 96.3, 97.4, 96.0 and 97.4, with their mean at 96.8. The distance of the lines is 3.35.")
def four(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.3, 1.25, 9.6, 6.2), (0.4, 8.6), (95, 102))
    p.axes(range(1, 9), range(95, 103), "run", "")
    words(c, 1.4, 6.55, "result, mg/L", pos="right")
    up = [r for j, r in enumerate(RESULTS) if sign("G", j) > 0]
    down = [r for j, r in enumerate(RESULTS) if sign("G", j) < 0]
    hi, lo = mean(up), mean(down)
    assert round(sum(up), 1) == 400.5 and round(sum(down), 1) == 387.1 and round(hi - lo, 2) == 3.35
    for v, col in ((hi, ANALYTE), (lo, DISTURB)):
        p.level(v, color=col, dash="solid", width=1.3)
    for j, r in enumerate(RESULTS):
        x, y = p.at(j + 1, r)
        on = sign("G", j) > 0
        c.segment((x, y), (x, p.v(hi if on else lo)), color=tint(ANALYTE if on else DISTURB, 0.45), width=0.9)
        c.circle((x, y), 0.15, fill=ANALYTE if on else "white", color=ANALYTE if on else DISTURB, width=1.5)
    x = 10.05
    c.segment((x, p.v(lo)), (x, p.v(hi)), color=INK, width=1.1, arrow="<->")
    words(c, x + 0.2, (p.v(lo) + p.v(hi)) / 2, r"\textbf{3.35 mg/L}", pos="right")
    words(c, x, p.v(hi) + 0.4, "usual filter: 100.1", ANALYTE, pos="right")
    words(c, x, p.v(lo) - 0.4, "other filter: 96.8", DISTURB, pos="right")
    model(c, 13.3, 6.55)


def bars(c, p, results, s, border, right):
    """The seven effects as bars from zero, with the band of twice the scatter of an effect."""
    _x0, y0, x1, y1 = p.frame
    a, b = p.u(-border), p.u(border)
    rect(c, a, y0, b, y1, tint(GREY, 0.82), layer=0)
    for u in (a, b):
        c.segment((u, y0), (u, y1), color=GREY, width=0.9, dash="dashed")
    assert round(2 * s / math.sqrt(2), 1) == border
    names = right
    for i, (k, name) in enumerate(names.items()):
        e = effect(k, results)
        y = p.v(6 - i)
        col = WRONG if abs(e) > border else GREY
        words(c, 0.2, y, rf"\textbf{{{k}}}", pos="right")
        words(c, 0.75, y, name, pos="right")
        rect(c, min(p.u(0), p.u(e)), y - 0.17, max(p.u(0), p.u(e)) + 0.001, y + 0.17, col, layer=5)
        words(c, x1 + 0.2, y, f"{e:.2f}" if e >= 0 else f"$-${-e:.2f}", col, pos="right")
    c.segment((p.u(0), y0), (p.u(0), y1), color=INK, width=0.9)


@figure("a3-13-which-effects-count", size=(FULL, 2.6), kind="graph",
        alt="Seven bars from zero. Share of methanol minus 0.35, warmth of the column minus 1.25, flow minus 0.05, wavelength 0.10, another column 0, age of the standard minus 0.50, filter 3.35 milligrams in a litre. A grey band goes from minus 2.8 to 2.8. Only the bar of the filter comes out of it.")
def which(c):
    page(c, FULL, 2.6)
    p = Plot(c, (5.2, 1.25, 12.0, 6.35), (-4, 4), (-0.7, 6.7))
    bars(c, p, RESULTS, 2, 2.8, SWITCH)
    p.axes(range(-4, 5, 2), (), "effect, mg/L", "", left=False)
    model(c, 13.3, 0.4)


@figure("a3-13-answer-eight-runs", size=(NARROW, 2.6), kind="graph",
        alt="Seven bars from zero for the method for tea. Share of methanol 1.50, warmth of the column minus 0.05, flow minus 0.10, wavelength 0.65, kind of cup 0.10, age of the standard 0.55, time of shaking minus 2.85 milligrams in a litre. A grey band goes from minus 1.7 to 1.7. Only the time of shaking comes out of it.")
def answer(c):
    page(c, NARROW, 2.6)
    p = Plot(c, (4.7, 1.25, 10.7, 6.35), (-4, 4), (-0.7, 6.7))
    bars(c, p, TEA, 1.2, 1.7, TEA_SWITCH)
    p.axes(range(-4, 5, 2), (), "effect, mg/L", "", left=False)
    model(c, 11.9, 0.4)


@figure("a3-13-forty-two-tests", size=(FULL, 2.8), kind="graph",
        alt="Six rows of seven dots on an axis from 0 to 1 for the p-value: time and area for trigonelline, caffeoylquinic acid and caffeine. A dashed line stands at 0.05. Two dots lie at its left: the time of caffeoylquinic acid at 0.032 and the area of caffeine at 0.013, both for the wavelength. All others lie at the right, strewn over the whole axis.")
def many(c):
    page(c, FULL, 2.8)
    with open(ROOT / "data/A3/validated-methods/extract/forty-two-tests.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    p = Plot(c, (5.2, 1.3, 13.0, 6.3), (0, 1), (-0.6, 5.6))
    rect(c, p.u(0), 1.3, p.u(0.05), 6.3, tint(WRONG, 0.85), layer=0)
    p.upright(0.05, color=WRONG)
    low = n = 0
    for i, (key, name) in enumerate((("trigonelline_time", "trigonelline, time"), ("trigonelline_area", "trigonelline, area"), ("caffeoylquinic_time", "caffeoylquinic acid, time"),
                                     ("caffeoylquinic_area", "caffeoylquinic acid, area"), ("caffeine_time", "caffeine, time"), ("caffeine_area", "caffeine, area"))):
        y = p.v(5 - i)
        words(c, 5.0, y, name, pos="left")
        c.segment((p.u(0), y), (p.u(1), y), color=tint(GREY, 0.7), width=0.5, layer=0)
        for r in rows:
            v = float(r[key])
            n += 1
            hit = v < 0.05
            low += hit
            assert not hit or r["change"] == "wavelength"
            c.circle((p.u(v), y), 0.14 if hit else 0.11, fill=WRONG if hit else "white", color=WRONG if hit else ANALYTE, width=1.2)
    assert (n, low, round(n * 0.05, 1)) == (42, 2, 2.1)
    p.axes((0, 0.2, 0.4, 0.6, 0.8, 1.0), (), "p-value of one change", "", fx="{:.1f}")
    words(c, p.u(0.05) + 0.15, 6.65, "border 0.05", WRONG, pos="right")
