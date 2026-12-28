"""P10, Chapter 6, Sections 6.5 and 6.6. A lamp and wet paint, two ways out, a box in a beam, four measures, a headline, and one source in four units."""

# names
from _p10_06 import BACK, FILL, FULL, GREY, LINE, MAIN, MARK, PULL, RIGHT, curve, figure, grid, mark, math, page, panel, person, plot, rect, says, tint, wave, words
# end

PAINT, LAMP = "#B91C1C", "#B45309"


@figure("p10-06-lamp-and-paint", size=(FULL, 3.0), kind="drawing",
        alt="Two rooms, each with a person inside and the same person outside. In the left room a lamp shines on the person; outside nothing is on the person. In the right room the wall has wet paint and the person has touched it; outside there is paint on the sleeve and on the floor.")
def lamp(c):
    page(c, FULL, 3.0)
    for k, (x, t) in enumerate(((0.3, "a lamp"), (7.0, "wet paint"))):
        panel(c, x, 0.75, x + 6.35, 7.2, r"\textbf{" + t + "}")
        rect(c, x + 0.3, 1.6, x + 3.6, 6.3, colour=LINE, width=1.6, fill=tint("#D6B25E", 0.82) if k == 0 else "#ffffff", layer=FILL)
        rect(c, x + 3.53, 1.65, x + 3.68, 4.6, colour=None, width=0, fill="#ffffff", layer=MAIN)
        person(c, x + 2.2, 1.65, 3.2)
        person(c, x + 5.2, 1.65, 3.2)
        c.path([(x + 3.35, 3.1), (x + 4.35, 3.1)], arrow="->", color=PULL, width=2.0, layer=MARK)
        if k == 0:
            c.segment((x + 1.2, 6.3), (x + 1.2, 5.85), color=LINE, width=1.4)
            c.polygon([(x + 0.8, 5.5), (x + 1.6, 5.5), (x + 1.35, 5.85), (x + 1.05, 5.85)], fill=tint(LAMP, 0.3), color=LAMP, width=1.0, layer=MAIN)
            for a in (-0.5, 0.0, 0.5, 1.0):
                c.segment((x + 1.2 + 0.35 * a, 5.35), (x + 1.2 + 0.8 * a, 4.75), color=LAMP, width=1.3)
        else:
            rect(c, x + 0.36, 1.68, x + 0.75, 6.24, colour=None, width=0, fill=tint(PAINT, 0.25), layer=MAIN)
            for a, b in ((0.5, 5.2), (0.6, 3.9), (0.45, 2.6)):
                c.circle((x + a + 0.3, b), 0.09, fill=PAINT, color=None, width=0, layer=MAIN)
            for u in (2.2, 5.2):
                for a, b, r in ((-0.42, 3.4, 0.13), (-0.38, 3.1, 0.09), (-0.3, 3.75, 0.07)):
                    c.circle((x + u + a, b), r, fill=PAINT, color=PAINT, width=0.5, layer=MARK)
            for a in (4.0, 4.55, 5.85):
                c.circle((x + a, 1.64), 0.09, fill=PAINT, color=PAINT, width=0.5, layer=MARK)
        words(c, x + 1.95, 1.22, "inside", colour="mutedtext")
        words(c, x + 5.0, 1.18, ("it is over", "some comes along")[k], colour="mutedtext")
    says(c, 13.35, 0.45, "drawn")


@figure("p10-06-leaving-the-body", size=(FULL, 3.0), kind="graph",
        alt="Share that is left against the time in days. Three falling curves from 100 percent: decay only, half after 10 days; the body only, half after 5 days; both together, half after 3.3 days, the lowest curve.")
def leaving(c):
    a, b = 10.0, 5.0
    both = 1 / (1 / a + 1 / b)
    assert round(both, 1) == 3.3 and abs(0.5 ** (7 / a) * 0.5 ** (7 / b) - 0.5 ** (7 / both)) < 1e-12
    n, dt, t = 1.0, 0.0005, 0.0                                 # the same by small steps
    while n > 0.5:
        n -= n * math.log(2) * (1 / a + 1 / b) * dt
        t += dt
    assert abs(t - both) < 0.01
    page(c, FULL, 3.0)
    at = plot(c, (1.6, 1.4, 12.6, 6.5), (0, 20), (0, 100), (0, 5, 10, 15, 20), (0, 25, 50, 75, 100), "time, days", r"what is left in the body, \%", grid=True)
    for half, colour, dash, t, p in ((a, GREY, "dashed", "only decay: 10 days", (10.4, 57)), (b, "#B45309", "dashed", "only the body: 5 days", (10.3, 28.5)), (both, PULL, "solid", "both: 3.3 days", (0.35, 12))):
        curve(c, at, lambda u: 100 * 0.5 ** (u / half), 0, 20, colour=colour, width=2.4 if dash == "solid" else 1.7, dash=dash)
        mark(c, *at(half, 50), colour=colour)
        words(c, *at(*p), t, pos="right", colour=colour)
    says(c, 13.35, 0.25, "model, an invented substance")


@figure("p10-06-strawberries-in-a-beam", size=(FULL, 2.5), kind="drawing",
        alt="A box of strawberries on a belt at three places. Before the beam; in the beam, where green waves come from above and stop in the box; behind the beam, where nothing comes out of the box. Below stand the words: before, in the beam it gets a dose, afterwards it gives no rays.")
def berries(c):
    page(c, FULL, 2.5)
    c.segment((0.4, 1.75), (13.3, 1.75), color=LINE, width=2.2)
    for i in range(14):
        c.circle((0.75 + 0.94 * i, 1.6), 0.13, fill=tint(GREY, 0.5), color=LINE, width=0.8, layer=BACK)
    rect(c, 5.3, 4.75, 8.4, 5.7, colour=LINE, width=1.2, fill=tint(GREY, 0.7), layer=FILL)
    words(c, 6.85, 5.22, "source of the beam")
    for x in (5.85, 6.35, 6.85, 7.35, 7.85):
        wave(c, x, 4.7, x, 3.2, size=0.07)
    for x in (2.2, 6.85, 11.5):
        rect(c, x - 1.15, 1.77, x + 1.15, 2.6, colour="#8B5E34", width=1.2, fill=tint("#8B5E34", 0.7), layer=MAIN)
        for i in range(5):
            u, v = x - 0.9 + 0.45 * i, 2.82
            c.path([(u - 0.2, v + 0.12), (u, v + 0.2), (u + 0.2, v + 0.12), (u + 0.13, v - 0.1), (u, v - 0.24), (u - 0.13, v - 0.1)], closed=True, color="#9F1239", width=0.8, fill="#E11D48", layer=FILL)
            c.path([(u - 0.13, v + 0.18), (u, v + 0.28), (u + 0.13, v + 0.18)], color="#15803D", width=1.8, layer=MARK)
    for x in (3.65, 8.3):
        c.path([(x, 2.2), (x + 1.4, 2.2)], arrow="->", color=PULL, width=1.8)
    for x, t in ((2.2, ["before"]), (6.85, ["gets a dose,", "germs die"]), (11.5, ["gives no rays,", "no source came along"])):
        words(c, x, 0.8, t)
    says(c, 13.3, 6.0, "drawn")


@figure("p10-06-check-wash-or-wait", size=(FULL, 2.5), kind="drawing",
        alt="A table with four cases and four empty columns: more distance, washing or leaving it, waiting, nothing at all. The cases: an X-ray lamp stands in a hall and is switched on; dust with a half-life of 30 years lies on a glove; a spot with a half-life of two hours is on the floor of a closed room; a crate went through a beam yesterday.")
def wash(c):
    page(c, FULL, 2.5)
    rows = [("The case", ("more", "distance"), ("wash or", "leave it"), "wait", ("nothing", "at all")),
            (("An X-ray lamp stands in a hall,", "and it is switched on."), None, None, None, None), (("Dust with a half-life of 30 years", "lies on a glove."), None, None, None, None),
            (("A spot with a half-life of 2 hours", "is on the floor of a closed room."), None, None, None, None), (("A crate went through a beam", "yesterday."), None, None, None, None)]
    grid(c, 0.4, 6.05, (5.9, 1.75, 1.75, 1.75, 1.75), rows, height=1.1)


@figure("p10-06-headline-taken-apart", size=(FULL, 2.5), kind="drawing",
        alt="A strip of a newspaper with the headline: Radiation alarm: 600 becquerel found in cheese. Three questions stand around it with thin lines: of what, and in how much; which dose, for whom, in what time; compared with what.")
def headline(c):
    page(c, FULL, 2.5)
    rect(c, 0.6, 3.5, 13.1, 5.9, colour=LINE, width=1.1, fill="#FBFAF5", layer=FILL)
    words(c, 6.85, 5.05, r"\textbf{\Large Radiation alarm:}")
    words(c, 6.85, 4.2, r"\textbf{\Large 600 becquerel found in cheese!}")
    for k, (x, p, t) in enumerate(((2.35, (5.0, 3.95), ["Of which atoms,", "in how much?"]), (6.85, (7.0, 3.95), ["Which dose, for whom,", "in what time?"]), (11.35, (9.4, 3.95), ["Compared", "with what?"]))):
        panel(c, x - 2.0, 1.2, x + 2.0, 2.55, colour=RIGHT, share=0.9)
        words(c, x, 1.88, t)
        c.segment((x, 2.55), p, color=RIGHT, width=1.1, layer=MARK)
        c.circle((x - 1.75, 2.55), 0.24, fill=RIGHT, color=RIGHT, layer=MARK)
        words(c, x - 1.75, 2.55, str(k + 1), colour="#ffffff")
    says(c, 13.1, 0.5, "invented")


@figure("p10-06-becquerels-look-large", size=(FULL, 2.1), kind="graph",
        alt="Four bars on powers of ten for the same source, the potassium-40 of an adult: 4400 becquerel, 4.4 kilobecquerel, 0.0044 megabecquerel, 0.017 gram. The bars have very different lengths, though the source is the same.")
def large(c):
    page(c, FULL, 2.1)
    atoms = 4400 * 1.248e9 * 3.15576e7 / math.log(2)
    grams = atoms * 39.964 / 6.02214e23
    assert round(1000 * grams) == 17 and abs(1000 * grams - 1000 * 140 * 0.000117 * 39.964 / 39.0983) < 0.4        # the same from the share of the isotope
    x0, x1, lo, hi = 3.4, 11.4, -3, 4
    at = lambda v: x0 + (x1 - x0) * (math.log10(v) - lo) / (hi - lo)
    for k, (v, t, w) in enumerate(((4400, "becquerel", "4400 Bq"), (4.4, "kilobecquerel", "4.4 kBq"), (0.0044, "megabecquerel", "0.0044 MBq"), (grams, "gram", "0.017 g"))):
        y = 4.75 - 0.8 * k
        rect(c, x0, y - 0.26, at(v), y + 0.26, colour=PULL if k < 3 else "#B45309", width=1.0, fill=tint(PULL if k < 3 else "#B45309", 0.55), layer=FILL)
        words(c, x0 - 0.2, y, t, pos="left")
        words(c, at(v) + 0.15, y, r"\textbf{" + w + "}", pos="right")
    c.segment((x0, 1.7), (x0, 5.15), width=1.0)
    c.path([(x0, 1.7), (x1 + 0.3, 1.7)], arrow="->", width=1.0)
    for p, t in ((-3, "0.001"), (-1, "0.1"), (1, "10"), (3, "1000")):
        c.segment((at(10.0**p), 1.7), (at(10.0**p), 5.15), color="light", width=0.7, layer=BACK)
        words(c, at(10.0**p), 1.38, t)
    words(c, (x0 + x1) / 2, 0.9, "the number that you write", colour="mutedtext")
    says(c, 13.35, 0.35, "computed: one and the same source")
