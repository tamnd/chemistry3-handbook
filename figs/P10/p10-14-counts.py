"""P10, Chapter 14: counted, estimated, feared."""

# names
from _p10_fal import BACK, FULL, GREY, IODINE, NEW, RELEASED, TESTS, bars, curve, figure, grid, math, page, panel, person, plot, rect, says, tint, under, words
# end

COUNTED, ESTIMATED, FEARED = "#15803D", "#1D4ED8", "#A16207"


@figure("p10-14-count-estimate-fear", size=(FULL, 2.9), kind="drawing",
        alt="Three cards. Counted: 30 workers died within weeks; question: who has the list? Estimated: the mean dose of 115,000 people was 30 millisievert; question: with which model, in which range? Feared: nobody will ever be healthy here again; question: who fears it, and what do they miss?")
def count(c):
    page(c, FULL, 2.9)
    cards = (("counted", COUNTED, ["30 workers died", "within weeks"], ["Who has the list?"]), ("estimated", ESTIMATED, ["The mean dose of", "115,000 people", "was 30 mSv"], ["With which model?", "In which range?"]),
             ("feared", FEARED, ["``Nobody will ever", "be healthy", "here again''"], ["Who fears it?", "What do they miss?"]))
    for k, (t, colour, a, b) in enumerate(cards):
        x = 0.3 + 4.45 * k
        c.rounded_rect(x, 0.7, x + 4.2, 7.0, 0.18, color=colour, width=1.4, fill=tint(colour, 0.92), layer=BACK)
        words(c, x + 2.1, 6.55, r"\textbf{" + t + "}", colour=colour)
        words(c, x + 2.1, 5.35, a)
        c.segment((x + 0.4, 4.15), (x + 3.8, 4.15), color=colour, width=0.9)
        words(c, x + 2.1, 1.35, b)
        if k == 0:
            for j in range(10):
                for i in range(3):
                    rect(c, x + 0.62 + 0.31 * j, 2.3 + 0.5 * i, x + 0.8 + 0.31 * j, 2.62 + 0.5 * i, colour=colour, width=0.8, fill=tint(colour, 0.5))
        elif k == 1:
            f = lambda u: 1.55 * math.exp(-u * u / 2)
            at = lambda u, v: (x + 2.1 + 0.55 * u, 2.2 + v)
            under(c, at, f, -2.8, 2.8, colour, 0.7)
            curve(c, at, f, -2.8, 2.8, colour)
        else:
            words(c, x + 2.1, 2.95, r"\Huge ?", colour=colour)
    says(c, 13.4, 0.3, "our sorting")


@figure("p10-14-doses-of-groups", size=(FULL, 2.4), kind="graph",
        alt="Four flat bars in millisievert. Workers of 1986 to 1990: 120. People who had to leave in 1986: 30. Residents of regions with a deposit, in 20 years: 9. Nature, in 20 years: 48.")
def doses(c):
    page(c, FULL, 2.4)
    s = 6.0 / 140
    for v in (0, 40, 80, 120):
        x = 5.9 + s * v
        c.segment((x, 1.25), (x, 5.6), color="light", width=0.7, layer=BACK)
        words(c, x, 0.95, str(v))
    c.segment((5.9, 1.25), (5.9, 5.6), width=1.0)
    rows = [(["530,000 workers,", "1986 to 1990"], 120), (["115,000 people who had", "to leave in 1986"], 30), (["residents of regions with", "a deposit, in 20 years"], 9), (["nature, in 20 years"], 48)]
    for k, (t, v) in enumerate(rows):
        y, colour = 5.05 - 1.05 * k, GREY if k == 3 else NEW
        words(c, 5.7, y, t, pos="left", line=0.38)
        rect(c, 5.9, y - 0.27, 5.9 + s * v, y + 0.27, colour=colour, width=1.0, fill=tint(colour, 0.5))
        words(c, 6.02 + s * v, y, r"\textbf{" + str(v) + "}", pos="right")
    words(c, 8.6, 0.42, "mean effective dose in mSv", colour="mutedtext")
    says(c, 13.4, 0.2, "not our numbers: the page of UNSCEAR")


@figure("p10-14-too-small-to-see", size=(FULL, 2.7), kind="graph",
        alt="Two bell curves over the number of cases among 100,000 people. The first has its middle at 39,000, the second at 39,100. Each is so wide, 154 to each side, that they nearly cover each other.")
def small(c):
    page(c, FULL, 2.7)
    s = math.sqrt(1e5 * 0.39 * 0.61)
    assert round(s) == 154
    at = plot(c, (1.2, 1.4, 12.6, 5.7), (38400, 39700), (0, 1.12), range(38400, 39701, 200), [], "cases among 100,000 people", "how often", tick=lambda v: f"{v:,}")
    for m, colour in ((39000, TESTS), (39100, NEW)):
        f = lambda v, m=m: math.exp(-((v - m) / s) ** 2 / 2)
        under(c, at, f, 38400, 39700, colour, 0.86)
        curve(c, at, f, 38400, 39700, colour, 2.0)
        c.segment(at(m, 0), at(m, 1), color=colour, width=1.1, dash="dashed")
    words(c, at(38800, 0)[0] - 0.1, at(0, 0.62)[1], ["without the dose:", "39,000"], pos="left", colour=TESTS)
    words(c, at(39330, 0)[0] + 0.1, at(0, 0.62)[1], ["with the dose:", "39,100"], pos="right", colour=NEW)
    y = at(0, 0.28)[1]
    c.path([at(39000, 0.28), at(39000 - s, 0.28)], arrow="->", color=TESTS, width=1.2)
    words(c, at(39000 - s / 2, 0)[0], y + 0.25, "154")
    says(c, 13.4, 0.3, "computed")


@figure("p10-14-two-accidents-two-tables", size=(FULL, 3.4), kind="drawing",
        alt="A table with the columns 1986 and 2011. Iodine-131 into the air 1760 and 120 petabecquerel, caesium-137 85 and 10. Came down: over much of Europe; mostly on the sea. Milk: in many villages not controlled in time; controlled within days. Had to leave: 115,000 and later 220,000 more; 118,000. Seen in the health of residents: more cancers of the thyroid; no rise that can be traced to the radiation.")
def two(c):
    page(c, FULL, 3.4)
    a, b = RELEASED["1986"], RELEASED["2011"]
    rows = (("", "1986, Chernobyl", "2011, Fukushima"), ("iodine-131 into the air", f"{a['I']} PBq", f"{b['I']} PBq"), ("caesium-137 into the air", f"{a['Cs']} PBq", f"{b['Cs']} PBq"),
            ("came down", "over much of Europe", "mostly on the sea"), ("milk", ["in many villages", "not controlled in time"], "controlled within days"), ("had to leave", ["115,000, and later", "220,000 more"], "118,000"),
            (["seen in the health", "of residents"], ["more cancers", "of the thyroid"], ["no rise that can be", "traced to the radiation"]))
    grid(c, 0.4, 8.1, (4.0, 4.4, 4.5), rows, height=(0.8, 0.8, 0.8, 0.8, 1.15, 1.15, 1.15))
    says(c, 13.4, 0.55, "not our numbers: the reports of UNSCEAR")


@figure("p10-14-check-which-word", size=(FULL, 2.6), kind="drawing",
        alt="Five numbered sentences. 1: 30 workers died within weeks. 2: The mean dose of the 115,000 was 30 millisievert. 3: Until 2015 there were 19,233 cancers of the thyroid. 4: About a quarter of them is due to the radiation. 5: Nobody will ever be healthy here again.")
def word(c):
    page(c, FULL, 2.6)
    for k, t in enumerate(("30 workers died within a few weeks.", "The mean dose of the 115,000 was 30 mSv.", "Until 2015 there were 19,233 cancers of the thyroid.", "About a quarter of these was due to the radiation.", "``Nobody will ever be healthy here again.''")):
        y = 5.9 - 1.1 * k
        c.rounded_rect(1.0, y - 0.42, 12.7, y + 0.42, 0.14, color=GREY, width=1.0, fill=tint(GREY, 0.93))
        words(c, 1.5, y, r"\textbf{" + str(k + 1) + "}")
        words(c, 2.1, y, t, pos="right")
    says(c, 13.4, 0.35, "our choice of sentences")
