"""P10, Chapter 6, opening, Section 6.2, wrong ideas and summary. The stone with its three labels, and the three questions."""

# names
from _p10_06 import EV, FILL, FULL, GAMMA, GREY, LINE, MAIN, METAL, PULL, RIGHT, WRONG, YEAR, arrow, figure, from_activity, math, page, panel, person, rect, says, stone, tint, wave, words
# end

A, Q, M = 5000, 0.055, 70                       # Bq, MeV that stay from each decay, kg
MGY = 1e3 * from_activity(A, Q, M)
assert round(MGY, 2) == 0.02
assert abs(MGY - 1e3 * (A * YEAR) * (Q * 1e6 * EV) / M) < 1e-12     # the same, first decays and then joules


@figure("p10-06-opening-three-labels", size=(FULL, 2.3), kind="drawing",
        alt="A stone behind the glass of a museum case. Beside it stand three labels: 5000 becquerel; 0.02 milligray in a year; 0.02 millisievert in a year.")
def opening(c):
    page(c, FULL, 2.3)
    rect(c, 0.4, 0.45, 5.6, 1.05, colour=LINE, fill=tint("#8B5E34", 0.7), layer=FILL)
    rect(c, 0.6, 1.05, 5.4, 5.3, colour="#6BA3C7", width=1.4, fill=tint("#6BA3C7", 0.93), layer=FILL)
    c.segment((1.0, 4.9), (1.9, 3.9), color="#ffffff", width=2.5, layer=MAIN)
    stone(c, 3.0, 1.07, 2.6)
    for k, (big, small, colour) in enumerate((("5000 becquerel", "decays in each second", METAL), ("0.02 milligray in a year", "energy in each kilogram", RIGHT), ("0.02 millisievert in a year", "for the later health of people", "#7C3AED"))):
        y = 4.0 - 1.65 * k
        panel(c, 6.5, y, 13.3, y + 1.35, colour=colour, share=0.9)
        c.circle((6.95, y + 0.68), 0.12, fill="#ffffff", color=colour, width=1.2)
        words(c, 7.4, y + 0.9, r"\textbf{" + big + "}", pos="right")
        words(c, 7.4, y + 0.42, small, pos="right", colour="mutedtext")
    says(c, 13.3, 0.25, "invented")


@figure("p10-06-one-source-three-numbers", size=(FULL, 2.9), kind="drawing",
        alt="Three steps from left to right. The stone: how often, 5000 becquerel. A person beside it: how much energy in each kilogram, 0.02 milligray in a year. A table of weights: what does it mean for later health, 0.02 millisievert in a year. Between the steps stand the things one must know: time, place, energy, mass; then kind of ray and organs.")
def three(c):
    page(c, FULL, 2.9)
    w = 3.75
    xs = (0.3, 4.95, 9.6)
    for x, t in zip(xs, ("How often?", "How much energy?", "What weight?")):
        panel(c, x, 1.85, x + w, 7.0, r"\textbf{" + t + "}")
    stone(c, 2.15, 3.2, 1.7)
    for a in (35, 90, 145):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        wave(c, 2.15 + 1.35 * u, 4.1 + 1.0 * v, 2.15 + 2.0 * u, 4.1 + 1.75 * v, size=0.06, per=0.25)
    person(c, 7.35, 3.2, 2.95)
    for y in (4.0, 4.7, 5.4):
        wave(c, 5.15, y, 6.75, y, size=0.07)
    for k, (a, b) in enumerate((("gamma ray", r"$\times\,1$"), ("electron", r"$\times\,1$"), ("alpha", r"$\times\,20$"))):
        y = 5.7 - 0.75 * k
        rect(c, 10.0, y - 0.32, 12.95, y + 0.32, colour=GREY, width=0.8, fill="#ffffff" if k else tint(GAMMA, 0.8), layer=FILL)
        words(c, 10.15, y, a, pos="right")
        words(c, 12.45, y, b)
    words(c, 11.47, 3.55, "all organs alike", colour="mutedtext")
    for x, a, b in zip(xs, ("5000 Bq", "0.02 mGy", "0.02 mSv"), ("", "in one year", "in one year")):
        words(c, x + w / 2, 2.72 if b else 2.5, r"\textbf{" + a + "}")
        if b:
            words(c, x + w / 2, 2.25, b, colour="mutedtext")
    for x, t in ((4.5, ["place, time,", "energy, mass"]), (9.15, ["kind of ray,", "organs"])):
        arrow(c, x - 0.4, 1.35, x + 0.4, 1.35)
        words(c, x, 0.72, t)
    words(c, 0.4, 1.35, "What you must know:", pos="right", colour="mutedtext")
    says(c, 13.35, 0.72, "computed")


@figure("p10-06-error-three-names-for-one", size=(FULL, 1.75), kind="drawing",
        alt="A ruler with three scales, becquerel, gray and sievert, as inch and centimetre stand on one ruler. The whole ruler is crossed out in red.")
def ruler(c):
    page(c, FULL, 1.75)
    x0, x1 = 2.6, 12.8
    rect(c, x0 - 0.2, 0.75, x1 + 0.2, 4.0, colour=LINE, fill=tint("#D6B25E", 0.72), layer=FILL)
    for k, (t, colour) in enumerate((("becquerel", METAL), ("gray", RIGHT), ("sievert", "#7C3AED"))):
        y = 3.45 - 1.05 * k
        words(c, 0.4, y - 0.05, t, pos="right", colour=colour)
        n = (20, 10, 30)[k]
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            c.segment((x, y - (0.35 if i % 5 == 0 else 0.18)), (x, y + 0.1), color=colour, width=1.0)
        c.segment((x0, y + 0.1), (x1, y + 0.1), color=colour, width=1.0)
    c.segment((x0 - 0.5, 0.5), (x1 + 0.5, 4.25), color=WRONG, width=2.6)
    c.segment((x0 - 0.5, 4.25), (x1 + 0.5, 0.5), color=WRONG, width=2.6)
    says(c, 13.3, 0.2, "drawn; no such ruler exists")


@figure("p10-06-summary-three-questions", size=(FULL, 2.6), kind="drawing",
        alt="Three boxes joined by arrows. How many decays: becquerel. How much energy in each kilogram: gray. What does it mean for a group: sievert. On the first arrow: place, time, energy, mass. On the second: weights for rays and organs. Below, what kind of answer each one is: counted, measured or computed, a rule for planning.")
def summary(c):
    page(c, FULL, 2.6)
    w = 3.3
    for x, colour, big, unit, low in ((0.3, METAL, ["How many", "decays?"], "becquerel", ["counted"]), (5.2, RIGHT, ["How much energy", "in each kilogram?"], "gray", ["measured", "or computed"]),
                                      (10.1, "#7C3AED", ["What later harm", "in a group?"], "sievert", ["a rule", "for planning"])):
        panel(c, x, 2.6, x + w, 6.2, colour=colour, share=0.9)
        words(c, x + w / 2, 5.45, big)
        c.segment((x + 0.4, 4.8), (x + w - 0.4, 4.8), color=colour, width=0.9)
        words(c, x + w / 2, 4.2, r"\textbf{" + unit + "}")
        words(c, x + w / 2, 3.25, low, colour="mutedtext")
    for x, t in ((3.6, ["place, time,", "energy, mass"]), (8.5, ["weights for rays", "and organs"])):
        arrow(c, x + 0.1, 4.4, x + 1.5, 4.4)
        words(c, x + 0.8, 1.55, t)
        c.segment((x + 0.8, 2.0), (x + 0.8, 4.15), color=PULL, width=0.8, dash="dashed")
    words(c, 0.4, 1.55, "What you need:", pos="right", colour="mutedtext")
    says(c, 13.35, 0.4, "drawn")
