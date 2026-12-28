"""E3, Chapter 13, Section 2: the dose without an effect, the factor of a hundred, the scale of the sliding limit, and 31 days."""

from _e3_13 import (
    COMPUTED,
    FULL,
    GREY,
    GUARD,
    HEAT,
    INK,
    SMALL,
    SUGAR,
    dashed,
    dot,
    figure,
    graph,
    lines,
    math,
    np,
    page,
    panel,
    tint,
    way,
    words,
)

LIMIT, NOTHING_FOUND = 40.0, 4000.0            # aspartame in mg for each kg of the body and day
assert NOTHING_FOUND / 100 == LIMIT


@figure("e3-13-dose-without-effect", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The share of animals with a finding, in percent, for six groups with the invented doses 0, 1, 2, 3, 4 and 5 steps. The first four "
            "points lie at 2 to 3 percent. The fourth has a ring and the words last dose without an effect. The fifth is at 12 and "
            "the sixth at 42 percent. A model curve is flat first and then rises.")
def dose(c):
    page(c, FULL, 3.0)
    f = graph(c, (-0.3, 5.4), (0, 50), (1.4, 1.5, 9.9, 6.6), [0, 1, 2, 3, 4, 5], [0, 10, 20, 30, 40, 50], "dose, in steps", "animals with a finding, percent",
              xl=["0", "1", "2", "3", "4", "5"])
    xs = np.linspace(-0.3, 5.15, 200)
    f.trace(xs, [2.5 + 39.5 * (math.exp(1.05 * max(0, x - 3)) - 1) / (math.exp(2.1) - 1) if x > 3 else 2.5 for x in xs], COMPUTED, 2.0)
    for x, y in enumerate((2, 3, 2, 3, 12, 42)):
        dot(c, f.P((x, y)), kind="open", color=INK, r=0.12)
    u, v = f.P((3, 3))
    c.circle((u, v), 0.28, fill=None, color=GUARD, width=2.0)
    lines(c, u - 1.3, v + 2.0, ["the last dose", "without an effect"], color=GUARD)
    way(c, (u - 0.8, v + 1.4), (u - 0.2, v + 0.35), color=GUARD)
    lines(c, 11.7, 5.7, ["here a difference", "is found"], color=HEAT)
    way(c, (10.1, 5.7), (f.P((5, 42))[0] + 0.25, f.P((5, 42))[1]), color=HEAT)
    lines(c, 11.7, 1.95, ["no difference", "is found"], color=GREY)
    words(c, 11.7, 0.4, "open rings: invented", color=GREY, size=SMALL)


@figure("e3-13-factor-of-a-hundred", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three boxes with two arrows. 4000 milligrams for each kilogram and day, no effect was found in the rat. Divided by ten, from "
            "animals to people: 400. Divided by ten, from the average to the most sensitive person: 40, the limit for people.")
def hundred(c):
    page(c, FULL, 2.5)
    for x, number, more, color in ((2.0, "4000", ["no effect was", "found in the rat"], GREY), (6.75, "400", ["for an average", "person"], SUGAR), (11.4, "40", ["the limit", "for people"], GUARD)):
        panel(c, x - 1.55, 1.5, x + 1.55, 4.4, color, 0.88, 1.3)
        c.text((x, 3.65), rf"\textbf{{{number}}}", pos="center", gap=0, size="large")
        lines(c, x, 2.4, more)
    for x, more in ((4.37, "from animals to people"), (9.07, "from the average to the first who feels it")):
        way(c, (x - 0.72, 3.0), (x + 0.72, 3.0), color=HEAT, width=2.0)
        c.text((x, 3.45), r"$\div\,10$", pos="center", gap=0, color=HEAT)
        half = more.split(" to ")
        lines(c, x, 5.35, [half[0], "to " + half[1]], color=HEAT)
        dashed(c, (x, 4.85), (x, 3.8), color=HEAT)
    words(c, 6.75, 0.75, "all numbers in mg for each kg of the body and each day", color=GREY)


@figure("e3-13-limit-is-not-a-cliff", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="One scale from 0.1 to 10 000 milligrams for each kilogram and day, each step a factor of ten. A person of 60 kilograms who drinks "
            "two glasses with 125 milligrams each stands at 4.2, a tenth of the limit. The limit stands at 40. The highest dose at "
            "which no effect was found in animals stands at 4000. The colour changes slowly and has no edge at the limit.")
def cliff(c):
    page(c, FULL, 2.6)
    x0, x1, y = 0.9, 12.6, 3.0

    def at(v):
        return x0 + (x1 - x0) * (math.log10(v) + 1) / 5

    n = 100
    for k in range(n):
        a, b = x0 + (x1 - x0) * k / n, x0 + (x1 - x0) * (k + 1.3) / n
        c.polygon([(a, y), (min(b, x1), y), (min(b, x1), y + 0.8), (a, y + 0.8)], fill=tint(SUGAR, 0.95 - 0.6 * (k / n) ** 3), color=None)
    c.segment((x0, y), (x1, y), color=INK, width=1.0)
    for k in range(-1, 5):
        v = 10.0**k
        c.segment((at(v), y - 0.1), (at(v), y), color=INK, width=0.8)
        words(c, at(v), y - 0.4, {-1: "0.1", 4: "10 000"}.get(k, str(int(v)) if k >= 0 else ""), size=SMALL)
    words(c, (x0 + x1) / 2, y - 1.0, "mg for each kg of the body and each day")
    intake = 2 * 125 / 60
    for v, text, color in ((intake, ["the intake", "4.2"], COMPUTED), (LIMIT, ["the limit", "40"], GUARD), (NOTHING_FOUND, ["no effect found", "in animals, 4000"], HEAT)):
        c.segment((at(v), y - 0.05), (at(v), y + 1.3), color=color, width=2.4)
        lines(c, at(v), y + 1.85, text, color=color)
    c.path([(at(LIMIT), y - 1.4), (at(LIMIT), y - 1.65), (at(NOTHING_FOUND), y - 1.65), (at(NOTHING_FOUND), y - 1.4)], color=GREY, width=1.2)
    words(c, (at(LIMIT) + at(NOTHING_FOUND)) / 2, y - 2.05, "a factor of 100", color=GREY)
    lines(c, 2.9, y - 1.85, ["60 kg, two glasses", "of 125 mg each"], color=COMPUTED)


@figure("e3-13-check-over-the-limit", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A bar for each of 31 days, the intake in milligrams for each kilogram. Most bars are between 3 and 20. On day 17 the bar reaches 46. "
            "A line at 40 is the limit. The mean of all days is 11.")
def over(c):
    page(c, FULL, 2.8)
    f = graph(c, (0.2, 31.8), (0, 50), (1.3, 1.4, 11.3, 6.1), [1, 5, 10, 15, 20, 25, 30], [0, 10, 20, 30, 40, 50], "day", "intake, mg for each kg")
    days = [9, 6, 14, 11, 4, 18, 20, 8, 5, 12, 7, 3, 16, 9, 6, 13, 46, 10, 5, 8, 15, 12, 4, 7, 19, 11, 6, 9, 14, 8, 6]
    assert len(days) == 31 and round(sum(days) / 31) == 11
    for k, v in enumerate(days):
        a, b = f.P((k + 0.65, 0)), f.P((k + 1.35, v))
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(HEAT if v > 40 else COMPUTED, 0.45), color=HEAT if v > 40 else COMPUTED, width=0.8)
    c.segment(f.P((0.2, 40)), f.P((31.8, 40)), color=GUARD, width=2.0, dash="dashed")
    lines(c, 12.35, f.P((0, 40))[1], ["the limit,", "40"], color=GUARD)
    words(c, 12.35, 0.4, "invented", color=GREY, size=SMALL)


@figure("e3-13-problem-few-animals", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="The chance in percent that no animal of a group shows the harm, against the share of animals that would be harmed, from 0 to 50 percent. "
            "The curve for a group of 10 falls slowly: 35 percent at a share of 10 percent, and 5 percent at a share of 26. The curve "
            "for a group of 50 falls fast and is at half a percent at a share of 10. A dashed line marks 5 percent.")
def few(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 50), (0, 100), (1.4, 1.4, 11.4, 6.9), [0, 10, 20, 30, 40, 50], [0, 20, 40, 60, 80, 100], "share of animals that would be harmed, in percent",
              "chance that the group shows nothing, percent")
    xs = np.linspace(0, 50, 251)
    for n, color in ((10, HEAT), (50, COMPUTED)):
        f.trace(xs, [100 * (1 - x / 100) ** n for x in xs], color, 2.2)
    dashed(c, f.P((0, 5)), f.P((50, 5)))
    lines(c, 12.5, f.P((0, 5))[1] + 0.05, ["5 percent"], color=GREY)
    words(c, *f.P((13.5, 40)), "a group of 10", pos="right", color=HEAT)
    words(c, *f.P((4.6, 14.5)), "a group of 50", pos="right", color=COMPUTED)
