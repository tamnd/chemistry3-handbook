"""P10, Chapter 6, Section 6.3. A hundred people, groups with their play of chance, the people that a count needs, four lines to zero, and a check."""

# names
from _p10_06 import EACH, FILL, FULL, GREY, LINE, MAIN, MARK, METAL, PULL, RIGHT, SHARE, WRONG, curve, figure, grid, mark, math, page, people, person, plot, powers, random, rect, ring, says, tint, words
# end

DOSES = (20, 50, 100, 150, 200, 250, 300)
rng = random.Random(27)          # a start whose first two groups lie below 39 percent, as in about one of sixteen starts
PLAY = [round(rng.gauss(0, 1), 2) for _ in DOSES]                 # the play of chance of each group; figure.js has the same list
assert PLAY == [-0.93, -1.25, 0.64, -0.18, 1.71, 0.74, -0.48]


def group(dose, play, n):
    """The share with a cancer in a group of n people, and its standard uncertainty, both in percent."""
    u = math.sqrt(SHARE * (1 - SHARE) / n)
    return 100 * (SHARE + EACH * dose + play * u), 100 * u


def edge(n):
    """The dose at which the effect is as large as two standard uncertainties, in mSv."""
    return 2 * math.sqrt(SHARE * (1 - SHARE) / n) / EACH


assert round(edge(10_000), 1) == 97.5 and round(people(edge(10_000))) == 10_000


@figure("p10-06-hundred-people", size=(FULL, 2.7), kind="particles",
        alt="A hundred small signs of people in five rows of twenty. Thirty-nine are dark grey. One is an open sign with a ring around it. Sixty are pale.")
def hundred(c):
    page(c, FULL, 2.7)
    for i in range(100):
        x, y = 0.75 + 0.63 * (i % 20), 5.35 - 1.08 * (i // 20)
        kind = "one more" if i == 39 else ("any case" if i < 39 else "none")
        person(c, x, y, 0.88, colour={"any case": LINE, "none": "#B8BEC8", "one more": WRONG}[kind], share={"any case": 0.25, "none": 0.75, "one more": 0.95}[kind])
        if kind == "one more":
            c.path([(x + 0.3 * math.cos(math.pi * s / 30), y + 0.44 + 0.53 * math.sin(math.pi * s / 30)) for s in range(60)], closed=True, color=WRONG, width=1.6)
    for x, t, colour, share in ((0.6, "39 in any case", LINE, 0.25), (5.0, "1 more after 100 mSv", WRONG, 0.95), (10.0, "60 without a cancer", "#B8BEC8", 0.75)):
        c.circle((x, 0.45), 0.13, fill=tint(colour, share), color=colour, width=1.2)
        words(c, x + 0.3, 0.45, t, pos="right")


@figure("p10-06-dots-and-a-line", size=(FULL, 3.1), kind="graph",
        alt="Share of people with a cancer against the dose, from 0 to 320 millisievert. Seven open rings with upright bars lie around a rising straight line that starts at 39 percent. Below about 98 millisievert the ground is grey: there the bars are longer than the effect.")
def dots(c):
    page(c, FULL, 3.1)
    at = plot(c, (1.6, 1.5, 12.9, 6.75), (0, 320), (37, 43), (0, 50, 100, 150, 200, 250, 300), (37, 38, 39, 40, 41, 42, 43), "dose of each person in the group, mSv", "people with a cancer, of each 100", drop=0.72)
    (a, b), (d, e) = at(0, 37), at(edge(10_000), 43)
    rect(c, a, b, d, e, colour=None, width=0, fill=tint(GREY, 0.75), layer=FILL)
    words(c, (a + d) / 2, 6.3, ["effect smaller", "than the bar"])
    curve(c, at, lambda v: 100 * (SHARE + EACH * v), 0, 315, colour=PULL, width=1.6, dash="dashed")
    c.segment(at(0, 39), at(315, 39), color=LINE, width=0.9)
    words(c, 12.85, at(0, 39)[1] - 0.28, "without the dose", pos="left", colour="mutedtext")
    words(c, *at(272, 42.35), "the rule", colour=PULL)
    for v, z in zip(DOSES, PLAY):
        s, u = group(v, z, 10_000)
        (x, y0), (_, y1) = at(v, s - 2 * u), at(v, s + 2 * u)
        c.segment((x, y0), (x, y1), color=LINE, width=1.3, layer=MARK)
        for y in (y0, y1):
            c.segment((x - 0.1, y), (x + 0.1, y), color=LINE, width=1.3, layer=MARK)
        ring(c, *at(v, s), colour=LINE)
    says(c, 13.35, 0.2, "simulated, 10,000 people in each group")


@figure("p10-06-why-more-people-are-needed", size=(FULL, 2.9), kind="graph",
        alt="Number of people against the dose, both on powers of ten. A falling straight line goes from about a hundred million people at 1 millisievert to about ten thousand at 100 millisievert.")
def needed(c):
    page(c, FULL, 2.9)
    at = powers(c, (2.4, 1.3, 12.7, 6.3), (1, 300), (1e3, 3e8), ((0, "1"), (1, "10"), (2, "100")),
                ((3, "1000"), (4, "10,000"), (5, "100,000"), (6, "1 million"), (7, "10 million"), (8, "100 million")), "dose, mSv", "people in the group")
    c.path([at(1, people(1)), at(300, people(300))], color=PULL, width=1.9, layer=MAIN)
    for v, t, dx, dy, pos in ((1, "95 million", 0.25, 0.2, "right"), (10, "950,000", 0.2, 0.28, "right"), (100, "9500", 0.2, 0.28, "right")):
        x, y = at(v, people(v))
        mark(c, x, y)
        words(c, x + dx, y + dy, t, pos=pos)
    (x, y), (u, w) = at(3, people(3)), at(30, people(30))
    c.path([(x, y), (u, y), (u, w)], color=METAL, width=1.0, dash="dashed")
    words(c, (x + u) / 2, y + 0.25, "10 times the dose")
    words(c, u + 0.12, (y + w) / 2 + 0.55, ["100 times", "fewer people"], pos="right")
    says(c, 13.35, 0.2, "computed")


@figure("p10-06-four-lines-to-zero", size=(FULL, 3.0), kind="graph",
        alt="Extra chance against dose. At the right three points with bars. From them four lines lead to zero through a grey part without good data: A straight; B flat at first and then steeper; C zero up to a threshold and then rising; D above the straight line at small doses.")
def four(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.2, 1.3, 11.9, 6.5), (0, 3.2), (-0.12, 3.4), (0,), (0,), "dose", "extra chance")
    (a, b), (d, e) = at(0, -0.12), at(1, 3.4)
    rect(c, a, b, d, e, colour=None, width=0, fill=tint(GREY, 0.75), layer=FILL)
    words(c, (a + d) / 2, 6.1, ["here the counts", "see nothing"])
    c.segment(at(0, 0), at(3.2, 0), color=LINE, width=0.8)
    lines = {"A": (lambda v: v, PULL, "solid"), "B": (lambda v: 0.2 * v + 0.8 * v * v / 2.6, "#7C3AED", "dashed"),
             "C": (lambda v: max(0.0, 1.3 * (v - 0.6)), "#B45309", "dotted"), "D": (lambda v: v + 1.5 * v * math.exp(-1.6 * v), RIGHT, "dash dot")}
    for n, (f, colour, dash) in lines.items():
        assert f(0) == 0
        curve(c, at, f, 0, 3.0, colour=colour, width=1.8, dash=dash)
    assert lines["B"][0](0.5) < lines["A"][0](0.5) < lines["D"][0](0.5) and lines["C"][0](0.6) == 0
    for v, s in ((1.5, 1.42), (2.0, 2.08), (2.6, 2.62)):
        (x, y0), (_, y1) = at(v, s - 0.45), at(v, s + 0.45)
        c.segment((x, y0), (x, y1), color=LINE, width=1.3, layer=MARK)
        for y in (y0, y1):
            c.segment((x - 0.1, y), (x + 0.1, y), color=LINE, width=1.3, layer=MARK)
        ring(c, *at(v, s), colour=LINE)
    for k, (n, t) in enumerate((("D", "above the line"), ("A", "straight"), ("B", "flat, then steeper"), ("C", "a threshold"))):
        y = 3.6 - 0.55 * k
        colour = lines[n][1]
        c.segment((7.7, y), (8.6, y), color=colour, width=2.0, dash=lines[n][2])
        words(c, 8.75, y, r"\textbf{" + n + "}  " + t, pos="right")
    says(c, 13.35, 0.2, "model lines, invented points")


@figure("p10-06-check-what-does-the-line-say", size=(FULL, 1.95), kind="drawing",
        alt="A table with four sentences and an empty column. One: half the dose is half the chance. Two: in groups with much dose there were more cancers. Three: this small dose gave your uncle his cancer. Four: it is proved that nothing happens below 1 millisievert.")
def sentences(c):
    page(c, FULL, 1.95)
    rows = [("", "The sentence", "Rule, count or neither?")] + [(str(k + 1), t, None) for k, t in enumerate((
        "Half the dose is half the chance.", "In groups with much dose there were more cancers.", "This small dose gave your uncle his cancer.", "It is proved that nothing happens below 1 mSv."))]
    grid(c, 0.4, 4.7, (0.7, 8.1, 4.1), rows, height=0.8, left=(1,))
