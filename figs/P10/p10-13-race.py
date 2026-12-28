"""P10, Chapter 13: what is left of a nuclide at each hour, how far it gets on a road, and a plan for one morning."""

from _p10_pet import (BETA, CAPTURE, FULL, GAMMA, GREY, HALF, INK, MOTHER, OXY, PALE, SHINE, Plot, bold, card, comma, figure, left, lines, math, page, says, words)

NAMES = {"O": r"$^{15}$O", "C": r"$^{11}$C", "G": r"$^{68}$Ga", "F": r"$^{18}$F", "T": r"$^{99\mathrm{m}}$Tc"}
COLOR = {"O": GREY, "C": OXY, "G": CAPTURE, "F": MOTHER, "T": BETA}


@figure("p10-13-gone-by-noon", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Four falling curves from six in the morning to six in the evening. Carbon-11 is gone after about two hours. Of gallium-68 a tenth is left before ten. Of fluorine-18 half is left at ten to eight and a tenth at noon. Of technetium-99m half is left at noon.")
def gone_by_noon(c):
    """P10, Chapter 13, fig:pet-gone-by-noon."""
    page(c, FULL, 2.95)
    p = Plot(c, (1.5, 1.45, 12.0, 6.65), (6, 18), (0, 100))
    p.axes((6, 8, 10, 12, 14, 16, 18), (0, 25, 50, 75, 100), "hour of the day", "left of the portion of six in the morning, percent")
    p.upright(12, 0, 100, color="#B45309", width=1.0)
    for k in "CGFT":
        p.curve(lambda t, k=k: 100 * left(60 * (t - 6), HALF[k]), color=COLOR[k], width=2.4 if k == "F" else 1.4)
    assert [round(100 * float(left(m, HALF["F"]))) for m in (60, 110, 220, 360)] == [68, 50, 25, 10]
    p.squares([12, 12], [100 * float(left(360, HALF[k])) for k in "FT"], color=INK)
    p.text(12.15, 95, "noon", color="#B45309", pos="right")
    p.text(6.12, 6, NAMES["C"], color=COLOR["C"], pos="right")
    p.text(8.0, 14.5, NAMES["G"], color=COLOR["G"], pos="left")
    p.text(8.6, 47, NAMES["F"], color=COLOR["F"], pos="right")
    p.text(9.6, 76, NAMES["T"], color=COLOR["T"], pos="right")
    p.text(12.2, 16, "10 percent", color=COLOR["F"], pos="right")
    p.text(12.2, 56, "50 percent", color=COLOR["T"], pos="right")
    says(c, "computed")


@figure("p10-13-how-far-can-it-travel", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Five rows on a scale of kilometres that grows by tens. At 80 kilometres an hour a half is left after 3 kilometres for oxygen-15, 27 for carbon-11, 90 for gallium-68, 146 for fluorine-18 and 481 for technetium-99m. A tenth is left after a way 3.3 times as long.")
def how_far(c):
    """P10, Chapter 13, fig:pet-how-far-can-it-travel."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.9, 1.45, 12.6, 5.6), (0, math.log10(2000)), (0, 5))
    for v in (1, 10, 100, 1000):
        x = p.at(math.log10(v), 0)[0]
        c.segment((x, 1.45), (x, 5.6), color=PALE, width=0.7)
    p.axes([0, 1, 2, 3], (), "way at 80 km an hour, km", "", fx=lambda v: comma(10**v), left=False)
    want = (3, 27, 90, 146, 481)
    for j, (k, w) in enumerate(zip("OCGFT", want, strict=True)):
        y = 4.55 - j
        half = HALF[k] / 60 * 80
        tenth = half * math.log2(10)
        assert round(half) == w
        a, b = p.at(math.log10(half), y), p.at(math.log10(tenth), y)
        c.segment(a, b, color=COLOR[k], width=2.2)
        p.squares([math.log10(half)], [y], color=COLOR[k])
        c.segment((b[0], b[1] - 0.13), (b[0], b[1] + 0.13), color=COLOR[k], width=2.2)
        words(c, 1.7, a[1], NAMES[k], pos="left", color=COLOR[k])
        words(c, a[0], a[1] + 0.31, f"{w}", color=COLOR[k])
    words(c, 1.9, 6.15, "square: a half is left. End of the line: a tenth is left.", pos="right")
    says(c, "computed")


@figure("p10-13-check-plan-a-day", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A time line from six to noon. At six one portion arrives. Below are three cards for three examinations at eight, ten and twelve o'clock. Card A needs 20 parts, card B 10 parts, card C 5 parts, each at its own time.")
def plan_a_day(c):
    """P10, Chapter 13, fig:pet-plan-a-day."""
    page(c, FULL, 2.2)
    x = lambda h: 1.3 + 1.75 * (h - 6)
    c.arrow((x(6) - 0.4, 3.7), (x(12) + 1.0, 3.7), color=INK, width=1.4)
    for h in range(6, 13):
        c.segment((x(h), 3.58), (x(h), 3.82), color=INK, width=1.0)
        words(c, x(h), 3.2, f"{h}")
    words(c, x(6) - 0.4, 5.0, "the portion", pos="right")
    words(c, x(6) - 0.4, 4.55, "arrives", pos="right")
    c.arrow((x(6), 4.3), (x(6), 3.88), color=MOTHER, width=1.8)
    for h in (8, 10, 12):
        c.arrow((x(h), 4.65), (x(h), 3.88), color=SHINE, width=1.8)
        words(c, x(h), 4.95, "a picture")
    for j, (tag, n) in enumerate((("A", 20), ("B", 10), ("C", 5))):
        x0 = 1.0 + 3.95 * j
        card(c, x0, 0.75, x0 + 3.5, 2.35, color=GAMMA)
        bold(c, x0 + 0.45, 1.55, tag)
        lines(c, x0 + 1.0, 1.8, ("needs " + f"{n} parts", "at its hour"))
    says(c, "invented")
