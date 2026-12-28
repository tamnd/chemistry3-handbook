"""P10, Chapter 6, Sections 6.4 and the lab of the own year. The ladder, the parts of a year, a tub with an overflow, two people, a form and the year of a pilot."""

# names
from _p10_06 import BACK, FILL, FULL, GREY, LINE, MAIN, PULL, RIGHT, block, dot, figure, grid, line, math, page, plot, rect, says, table, tint, words
# end

RUNGS = ((0.0001, "one banana, as often counted", "years after it"), (0.051, "flight, Tokyo to Frankfurt", "14 hours"), (0.1, "X-ray of the chest", "an instant"), (0.17, "potassium in the body", "one year"),
         (3.0, "natural sources, world", "one year"), (6.2, "all sources, United States", "one year"), (9, "typical scan (CT)", "an examination"), (30, "people who left, 1986", "1986"), (120, "recovery workers", "1986 to 1990"))
FORM = (("radon and thoron in the air", "1.8", "M"), ("rays from the ground", "0.4", "M"), ("rays from space, at home", "0.3", "M"), ("food and the own body", "0.5", "M"))
REPORTS = {r["group"]: float(r["mSv"]) for r in table("means.csv", "accident-reports")}
SINGLE = {r["what"]: float(r["mSv"]) for r in table("single.csv")}
assert REPORTS["recovery workers"] == 120 and REPORTS["evacuated people"] == 30 and SINGLE["X-ray of the chest"] == 0.1


@figure("p10-06-dose-ladder", size=(FULL, 3.55), kind="graph",
        alt="A ladder of nine doses on powers of ten from 0.0001 to 1000 millisievert, from the bottom up: one banana 0.0001; flight from Tokyo to Frankfurt 0.051; X-ray of the chest 0.1; potassium in the body 0.17; natural sources in the world 3.0; all sources in the United States 6.2; a typical scan 9; people who had to leave in 1986, 30; recovery workers 120. Beside each rung stands its time. All rungs have the same colour.")
def ladder(c):
    page(c, FULL, 3.55)
    x0, x1, lo, hi = 5.0, 9.5, -4, 3

    def at(v):
        return x0 + (x1 - x0) * (math.log10(v) - lo) / (hi - lo)

    words(c, 0.3, 8.62, r"\textbf{What}", pos="right")
    words(c, 13.35, 8.62, r"\textbf{Time}", pos="left")
    words(c, (x0 + x1) / 2, 8.62, r"\textbf{Dose, mSv}")
    for p, t in ((-4, "0.0001"), (-2, "0.01"), (0, "1"), (2, "100")):
        c.segment((at(10.0**p), 0.95), (at(10.0**p), 8.3), color="light", width=0.8, layer=BACK)
        words(c, at(10.0**p), 0.62, t)
    for k, (v, what, time) in enumerate(RUNGS):
        y = 1.4 + 0.8 * k
        c.segment((x0, y), (at(v), y), color=RIGHT, width=2.4, layer=MAIN)
        dot(c, at(v), y, RIGHT, 0.12)
        words(c, 0.3, y, what, pos="right")
        words(c, at(v) + 0.2, y, r"\textbf{" + ("3.0" if v == 3 else f"{v:g}") + "}", pos="right")
        words(c, 13.35, y, time, pos="left", colour="mutedtext")
    c.path([(x0, 0.95), (x1 + 0.2, 0.95)], arrow="->", width=1.0)
    c.segment((x0, 0.95), (x0, 8.3), width=1.0)


@figure("p10-06-where-a-year-comes-from", size=(FULL, 3.0), kind="graph",
        alt="Bars for the parts of a year of a mean person in the United States, in millisievert. Medicine 3.0: computed tomography 1.47, nuclear medicine 0.77, interventional fluoroscopy 0.43, other X-rays 0.33. Nature 3.11: radon and thoron 2.28, space 0.33, the own body 0.29, the ground 0.21. Things of daily use 0.13. Work and industry are too small to see.")
def year(c):
    rows = table("year.csv")
    v = {r["part"]: float(r["mSv_in_a_year"]) for r in rows}
    total = sum(v.values())
    med, nature = (sum(float(r["mSv_in_a_year"]) for r in rows if r["group"] == g) for g in ("medicine", "nature"))
    assert round(total, 1) == 6.2 and round(100 * med / total) == 48 and round(100 * v["radon and thoron"] / total) in (36, 37)
    page(c, FULL, 3.0)
    names = (("radon and thoron", "radon and thoron", "nature"), ("computed tomography", "computed tomography", "medicine"), ("nuclear medicine", "nuclear medicine", "medicine"), ("interventional fluoroscopy", "X-rays during an operation", "medicine"),
             ("conventional radiography and fluoroscopy", "other X-ray pictures", "medicine"), ("space", "space", "nature"), ("internal", "the own body", "nature"), ("terrestrial", "the ground", "nature"), ("consumer", "things of daily use", "other"))
    colour = {"nature": "#15803D", "medicine": "#1D4ED8", "other": GREY}
    x0, s = 5.0, 3.1
    for k, (key, t, g) in enumerate(names):
        y = 7.1 - 0.62 * k
        rect(c, x0, y - 0.21, x0 + s * v[key], y + 0.21, colour=colour[g], width=1.0, fill=tint(colour[g], 0.5), layer=FILL)
        words(c, x0 - 0.2, y, t, pos="left")
        words(c, x0 + s * v[key] + 0.12, y, f"{v[key]:.2f}", pos="right")
    c.segment((x0, 1.85), (x0, 7.45), width=1.0)
    c.path([(x0, 1.85), (x0 + 2.5 * s, 1.85)], arrow="->", width=1.0)
    for t in (0, 0.5, 1, 1.5, 2):
        c.segment((x0 + s * t, 1.77), (x0 + s * t, 1.85), width=0.8)
        words(c, x0 + s * t, 1.52, f"{t:g}")
    words(c, x0 + 1.25 * s, 1.08, "mSv in one year", colour="mutedtext")
    for k, (g, t) in enumerate((("nature", f"nature, together {nature:.1f}"), ("medicine", f"medicine, together {med:.1f}"), ("other", "other"))):
        y = 4.2 - 0.6 * k
        rect(c, 9.4, y - 0.16, 9.72, y + 0.16, colour=colour[g], width=0.9, fill=tint(colour[g], 0.5), layer=FILL)
        words(c, 9.9, y, t, pos="right")
    words(c, 0.3, 0.4, "Work and industry have less than 0.01 mSv.", pos="right", colour="mutedtext")


@figure("p10-06-potassium-has-a-level", size=(FULL, 2.5), kind="drawing",
        alt="Two tubs with an overflow at the same height. The stream that runs into the right one is about a quarter wider than the stream into the left one. The water stands at the same level in both. From the right one more water runs out at the overflow.")
def level(c):
    page(c, FULL, 2.5)
    water = "#6BA3C7"
    for x, t, w in ((0.6, "usual food", 0.16), (7.4, "two bananas more each day", 0.20)):
        rect(c, x + 0.6, 1.5, x + 4.0, 3.9, colour=None, width=0, fill=tint(water, 0.6), layer=FILL)
        c.path([(x + 0.6, 5.0), (x + 0.6, 1.5), (x + 4.0, 1.5), (x + 4.0, 3.68)], color=LINE, width=2.0, layer=MAIN)
        c.path([(x + 4.0, 4.4), (x + 4.0, 5.0)], color=LINE, width=2.0, layer=MAIN)
        c.path([(x + 4.0, 4.4), (x + 4.7, 4.4), (x + 4.7, 3.2)], color=LINE, width=1.6, layer=MAIN)
        c.path([(x + 4.0, 3.68), (x + 4.25, 3.68), (x + 4.25, 3.2)], color=LINE, width=1.6, layer=MAIN)
        rect(c, x + 1.5 - w / 2, 3.9, x + 1.5 + w / 2, 5.5, colour=None, width=0, fill=water, layer=FILL)
        rect(c, x + 4.47 - w / 2, 1.5, x + 4.47 + w / 2, 3.68, colour=None, width=0, fill=water, layer=FILL)
        c.segment((x + 0.6, 3.9), (x + 4.0, 3.9), color=PULL, width=1.4, dash="dashed", layer=MAIN)
        words(c, x + 2.3, 2.7, ["140 g of potassium", "4400 Bq"])
        words(c, x + 2.3, 5.95, r"\textbf{" + t + "}")
        words(c, x + 1.75, 5.2, "in", pos="right", colour="mutedtext")
        words(c, x + 4.75, 2.1, "out", pos="right", colour="mutedtext")
        words(c, x + 2.3, 1.05, "0.17 mSv in a year")
    says(c, 13.35, 0.35, "drawn")


@figure("p10-06-check-two-doses", size=(FULL, 2.5), kind="graph",
        alt="Dose in each hour against the time, 0 to 12 hours. Person P: 4 microsievert in each hour, from hour 2 to hour 4. Person Q: 1 microsievert in each hour, all the 12 hours. The ground has a net of squares, each one is 1 microsievert.")
def two(c):
    assert 4 * 2 == 8 and 1 * 12 == 12
    page(c, FULL, 2.5)
    at = plot(c, (1.4, 1.3, 12.6, 5.3), (0, 12), (0, 5), (0, 2, 4, 6, 8, 10, 12), (0, 1, 2, 3, 4, 5), "time, hours", "dose in each hour, µSv", grid=True)
    for u in range(1, 12, 2):
        c.segment(at(u, 0), at(u, 5), color="light", width=0.6, layer=BACK)
    block(c, at, 2, 4, 4, "#B45309")
    line(c, at, [(0, 0), (2, 0), (2, 4), (4, 4), (4, 0), (12, 0)], colour="#B45309", width=1.9)
    block(c, at, 0, 12, 1, PULL, share=0.85)
    line(c, at, [(0, 1), (12, 1)], colour=PULL, width=1.9)
    words(c, *at(4.45, 3.5), "P", colour="#B45309")
    words(c, *at(9, 1.4), "Q", colour=PULL)
    says(c, 13.35, 0.2, "invented")


@figure("p10-06-own-year", size=(FULL, 3.0), kind="drawing",
        alt="An empty form with the columns Line, mSv in my year, and M or C. The lines: radon and thoron in the air; rays from the ground; rays from space, at home; food and the own body; hours in the air times 0.004; examinations, only if I want to; sum. The columns for the numbers are empty.")
def own(c):
    page(c, FULL, 3.0)
    rows = [("Line", "mSv in my year", "M or C")] + [(t, None, None) for t, _, _ in FORM] + [("hours in an aeroplane: ..... times 0.004", None, None), ("examinations (only if I want to)", None, None), (r"\textbf{sum}", None, None)]
    y = grid(c, 0.4, 7.35, (7.9, 3.1, 1.9), rows, height=0.76)
    words(c, 0.4, y - 0.4, "M: a mean over many people.  C: counted from my own life.", pos="right", colour="mutedtext")
    words(c, 13.3, y - 0.4, "Private", pos="left", colour="mutedtext")


@figure("p10-06-problem-year-of-a-pilot", size=(FULL, 2.4), kind="drawing",
        alt="A filled form of an invented pilot. Radon and thoron 1.8, ground 0.4, space at home 0.3, food and the own body 0.5. The line for 700 hours in the air is empty, and so is the sum.")
def pilot(c):
    page(c, FULL, 2.4)
    rows = [("Line", "mSv in the year", "M or C")] + list(FORM) + [("700 hours in an aeroplane", None, None), (r"\textbf{sum}", None, None)]
    y = grid(c, 0.4, 5.85, (7.9, 3.1, 1.9), rows, height=0.7)
    says(c, 13.3, y - 0.35, "invented")
