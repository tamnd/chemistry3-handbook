"""P10, Chapter 12, section 1: the years of the fifteen elements, the road to a name, the half-lives, the far end of the chart, four statements."""

from _p10_12 import BACK, COLD, DAY, FLEROVIUM, FULL, GREY, INK, MARK, PALE, WRONG, YEAR, Plot, bold, card, figure, lines, math, numbers, page, rect, rows, soft, step, tint, words

# The year of the first accepted atoms and the year of the name, from the pages that the caption names
YEARS = {104: ("Rf", 1969, 1997), 105: ("Db", 1970, 1997), 106: ("Sg", 1974, 1997), 107: ("Bh", 1981, 1997), 108: ("Hs", 1984, 1997), 109: ("Mt", 1982, 1997),
         110: ("Ds", 1994, 2003), 111: ("Rg", 1994, 2004), 112: ("Cn", 1996, 2010), 113: ("Nh", 2003, 2016), 114: ("Fl", 1999, 2012), 115: ("Mc", 2003, 2016),
         116: ("Lv", 2000, 2012), 117: ("Ts", 2009, 2016), 118: ("Og", 2002, 2016)}
LONGEST = [(int(r["protons"]), r["symbol"], float(r["half_life_s"])) for r in rows("longest-lived", "longest.csv")]


@figure("p10-12-new-elements-to-2016", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="The elements 104 to 118 from below to above, years to the right. For each element a filled dot for the first atoms and an open ring for the name, with a line between them. "
            "The dots go from 1969 to 2009. The rings stand in groups at 1997, 2003 and 2004, 2010, 2012 and 2016. The longest line is that of rutherfordium, 28 years.")
def years(c):
    """fig:edg-new-elements."""
    page(c, 3.4)
    f = Plot(c, (1.55, 1.05, 12.95, 8.35), (1965, 2020), (103.3, 118.7))
    f.axes(numbers(range(1970, 2021, 10)), [], "year", grid=False)
    for x in range(1970, 2021, 10):
        c.segment(f.at(x, 103.3), f.at(x, 118.7), color="#E5E7EB", width=0.5, layer=BACK)
    for z, (name, atoms, named) in YEARS.items():
        assert atoms < named
        c.segment(f.at(atoms, z), f.at(named, z), color=PALE, width=1.6)
        f.dot(atoms, z, FLEROVIUM, 0.11)
        f.dot(named, z, WRONG, 0.11, full=False)
        words(c, 1.4, f.at(1965, z)[1], f"{z} {name}", "left", size="footnotesize")
    f.text(1974, 106, "first atoms", "left", dx=-0.25, color=FLEROVIUM)
    f.text(1997, 106, "name", "right", dx=0.25, color=WRONG)
    assert min(v[1] for v in YEARS.values()) == 1969 and max(v[1] for v in YEARS.values()) == 2009 and YEARS[106][2] - YEARS[106][1] == 23


@figure("p10-12-who-says-it-is-new", size=(FULL, 1.8), aspect="auto", kind="story",
        alt="Five boxes in a row with arrows between them: a claim, a check by others, a board of chemists and physicists, a proposal by the team, five months for objections. Then the name. "
            "From the second, third and fifth box an arrow goes back to the start with the words wait or fall back.")
def road(c):
    """fig:edg-who-says."""
    page(c, 1.8)
    boxes = (("a claim", "the team"), ("a check", "by others"), ("a board", "both sciences"), ("a proposal", "the team"), ("five months", "all may object"))
    wide, gap = 2.12, 0.26
    c.view(0, 13.46, 0.85, 0.85 + 2.54 * 1.8)
    for k, (name, who) in enumerate(boxes):
        x = 0.1 + k * (wide + gap)
        gate = k in (1, 2, 4)
        card(c, x, 2.9, x + wide, 4.35, WRONG if gate else FLEROVIUM, 0.9, 1.2)
        words(c, x + wide / 2, 3.88, bold(name))
        words(c, x + wide / 2, 3.35, who, size="footnotesize")
        step(c, (x + wide + 0.02, 3.62), (x + wide + gap - 0.02, 3.62))
        if gate:
            m = x + wide / 2
            c.segment((m, 2.9), (m, 1.75), color=WRONG, width=1.3, dash="dashed")
            words(c, m + 0.12, 2.35, "no", "right", color=WRONG)
    c.path([(0.1 + 4 * (wide + gap) + wide / 2, 1.75), (1.1, 1.75), (1.1, 2.82)], color=WRONG, width=1.3, dash="dashed", arrow="->")
    words(c, 6.5, 1.3, "the claim waits, or it falls back to the start", color=WRONG)
    words(c, 12.75, 3.62, bold("name"), color=FLEROVIUM)
    words(c, 6.7, 4.95, "At each red gate somebody else has to say yes.")


@figure("p10-12-lifetimes-fall", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="The longest known half-life against the number of protons from 90 to 118, each step of the scale a factor of a thousand. Thorium and uranium stand at billions of years. "
            "Then the points fall, with fermium at 100 days and rutherfordium at an hour. From 105 to 112 they stay between a minute and a day. Behind it they fall again, over flerovium with 19 seconds to oganesson with 0.6 milliseconds.")
def fall(c):
    """fig:edg-lifetimes."""
    page(c, 3.4)
    f = Plot(c, (2.35, 1.1, 13.1, 8.0), (89, 119), (1e-4, 1e19), (False, True))
    ticks = ((1e-3, "1 ms"), (1.0, "1 s"), (1e3, "17 min"), (1e6, "12 d"), (1e9, "32 y"), (1e12, "32,000 y"), (1e15, "32 million y"), (1e18, "32 billion y"))
    assert abs(1e6 / DAY - 11.6) < 0.1 and abs(1e9 / YEAR - 31.7) < 0.1
    f.axes(numbers(range(90, 119, 4)), ticks, "number of protons", "longest known half-life")
    f.curve([z for z, _, _ in LONGEST], [t for _, _, t in LONGEST], PALE, 1.4)
    below = {91, 93, 95, 97, 99, 101, 102, 106, 108, 109, 112, 113, 115}
    for z, name, t in LONGEST:
        f.dot(z, t, FLEROVIUM if z >= 104 else GREY, 0.1)
        f.text(z, t, name, dy=-0.33 if z in below else 0.33, size="footnotesize", color=FLEROVIUM if z >= 104 else INK)
    f.text(104.6, 1e13, "teal: the superheavy elements", "right", color=FLEROVIUM)
    level = [t for z, _, t in LONGEST if 105 <= z <= 112]
    assert min(level) > 60 and max(level) < 2 * DAY and 5e20 < LONGEST[0][2] / LONGEST[-1][2] < 1e21


def shade(t):
    """The colour of a square for a half-life in seconds: pale for a millisecond or less, dark for a year or more."""
    if t is None:
        return "white"
    k = min(max((math.log10(t) + 4) / 11, 0), 1)
    return tint(COLD, 0.88 - 0.88 * k)


@figure("p10-12-far-end-of-the-map", size=(FULL, 3.5), aspect="auto", kind="map",
        alt="The chart of nuclides from 100 to 118 protons and 141 to 185 neutrons. Squares for known isotopes make a narrow band that rises to the right. They are dark near 154 to 163 neutrons and pale at the upper end, which stops at 178 neutrons. "
            "To the right of it an oval with a dashed line lies around 184 neutrons and 114 protons. A small picture shows the whole chart with a frame around this corner.")
def corner(c):
    """fig:edg-far-end."""
    page(c, 3.5)
    x0, y0, s = 1.0, 1.2, 0.262

    def at(n, z):
        return x0 + (n - 140) * s, y0 + (z - 99.5) * s
    known = [(int(r["protons"]), int(r["neutrons"]), float(r["half_life_s"]) if r["half_life_s"] else None) for r in rows("longest-lived", "far-end.csv")]
    for z, n, t in known:
        x, y = at(n, z)
        rect(c, x - s / 2, y - s / 2, x + s / 2, y + s / 2, shade(t), GREY, 0.4)
    assert max(n for _, n, _ in known) == 178 and max(n for z, n, _ in known if z == 114) == 176
    # A sketch: an oval of ours around 184 neutrons and the numbers of protons that people have named
    c.path(soft([at(n, z) for n, z in ((179, 111), (183, 109.4), (187, 111), (188, 114), (186.5, 118.5), (182.5, 119.6), (179.2, 117.5), (178.3, 114))]), color=WRONG, width=1.5, dash="dashed", closed=True)
    lines(c, *at(183.3, 116.3), ["hoped for:", "longer lives"], color=WRONG)
    x, y = at(184, 100)
    c.segment((x, y - 0.3), at(184, 109.2), color=GREY, width=0.8, dash="dotted")
    words(c, x - 0.15, y + 0.6, "184", "left", color=GREY)
    for z in (100, 104, 108, 112, 114, 116, 118):
        words(c, x0 - 0.15 + s / 2, at(140, z)[1], str(z), "left", size="footnotesize")
    for n in range(145, 186, 5):
        words(c, at(n, 100)[0], y0 - 0.45, str(n), size="footnotesize")
    words(c, 6.7, 0.2, "neutrons")
    words(c, 0.45, y0 + 5.35, "protons", "right")
    words(c, *at(168.6, 118), "118, oganesson", "left")
    words(c, *at(166.4, 114), "114, flerovium", "left", color=FLEROVIUM)
    # the whole chart, small
    u0, v0, k = 1.9, 6.75, 0.0165
    card(c, u0 - 0.1, v0 - 0.12, u0 + 3.4, v0 + 2.06, GREY, 0.97, 0.6)
    for r in rows("longest-lived", "outline.csv"):
        z, a, b = (int(r[h]) for h in ("protons", "first_neutrons", "last_neutrons"))
        c.segment((u0 + a * k, v0 + z * k), (u0 + (b + 1) * k, v0 + z * k), color=GREY, width=0.6)
    rect(c, u0 + 141 * k, v0 + 99 * k, u0 + 189 * k, v0 + 119 * k, None, WRONG, 1.2, MARK)
    words(c, u0 + 3.2, v0 + 0.12, "the whole chart", "left", size="footnotesize")
    # the scale of the shades
    for j, (t, name) in enumerate(((1e-3, "1 ms"), (1.0, "1 s"), (3600.0, "1 h"), (DAY * 30, "1 month"))):
        x = 5.9 + 1.75 * j
        rect(c, x, 8.35, x + 0.28, 8.63, shade(t), GREY, 0.4)
        words(c, x + 0.38, 8.49, name, "right", size="footnotesize")


@figure("p10-12-check-which-is-heaviest", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="Four cards. A: Oganesson, 118, is the heaviest element that has been made. B: All superheavy elements live for less than a second. C: More neutrons make flerovium live longer, from 284 to 290. D: Nature stops at 118.")
def four(c):
    """fig:edg-check-heaviest."""
    page(c, 1.75)
    cards = (("A", "Oganesson, 118, is the heaviest", "element that has been made."), ("B", "All superheavy elements live", "for less than a second."),
             ("C", "More neutrons make flerovium", "live longer, from 284 to 290."), ("D", "Nature stops at 118.", ""))
    for k, (name, one, two) in enumerate(cards):
        x, y = 0.1 + 6.7 * (k % 2), 2.35 - 2.2 * (k // 2)
        card(c, x, y, x + 6.5, y + 1.95, GREY, 0.95)
        words(c, x + 0.45, y + 0.98, bold(name), color=COLD)
        if two:
            lines(c, x + 0.95, y + 1.22, [one, two], pos="right")
        else:
            words(c, x + 0.95, y + 0.98, one, "right")
