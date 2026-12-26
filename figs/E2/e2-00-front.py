"""The figures of the front matter of E2: a sentence in three columns, the four boxes, the graph of the chapters, a range, the kit and the plan
of the weeks."""

import re

from _e2_00 import (
    AIR,
    BACK,
    COLOUR,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    NAMES,
    SOIL,
    STUFF,
    WATER,
    WAYS,
    card,
    chapter,
    drop,
    figure,
    link,
    materials,
    page,
    point,
    sign,
    tint,
    words,
)

RANGES = [("calculated from the air", 575, 553, 586), ("from fields, cows, pipes and swamps", 669, 512, 849)]        # Tg a year, 2010 to 2019, as in Chapter 1


@figure("e2-00-three-columns", size=(FULL, 2.5), kind="drawing",
        alt="A sentence on a strip of paper, and three cards under it. Measured: 1936 ppb of methane, the mean of 2025. Calculated: 575 with a range of 553 to 586 Tg a year. Still argued about: do 165 or 248 Tg of it come from wetlands, lakes and rivers.")
def three_columns(c):
    page(c, FULL, 2.5)
    card(c, 0.6, 5.2, 12.86, 6.15, fill="#FFFBEB", color=INK)
    words(c, 6.73, 5.67, r"\emph{Methane in the air has reached a new record, and the wetlands are to blame.}")
    rows = [("measured", INK, "solid", ("1936 ppb", "of methane in the air,", "mean of the year 2025")),
            ("calculated", COMPUTED, "solid", ("575 [553 to 586] Tg", "come into the air in a year,", "2010 to 2019")),
            ("still argued about", STUFF, "dashed", ("165 or 248 Tg", "of it from wetlands,", "lakes and rivers?"))]
    for k, (head, ink, dash, text) in enumerate(rows):
        x = 2.25 + 4.48 * k
        c.arrow((x, 5.12), (x, 4.32), color=ink, width=1.1)
        c.rounded_rect(x - 2.1, 0.35, x + 2.1, 4.2, 0.14, color=ink, fill="white", width=1.3, dash=dash, layer=FILL)
        words(c, x, 3.72, rf"\textbf{{{head}}}", color=ink)
        c.segment((x - 1.8, 3.3), (x + 1.8, 3.3), color=ink, width=0.7)
        words(c, x, 2.6, rf"\textbf{{{text[0]}}}")
        words(c, x, 1.75, text[1])
        words(c, x, 1.25, text[2])


@figure("e2-00-four-boxes", size=(FULL, 3.4), kind="drawing",
        alt="Air at the upper left, living things at the upper right, soil at the lower left, water at the lower right, and a drop in the middle. Arrows go round: rain from the air to the soil, rivers and ground water from the soil to the water, the tap and fish from the water to living things, and smoke and gases from living things to the air. Each has the numbers of its chapters.")
def four_boxes(c):
    page(c, FULL, 3.4)
    left, right, high, low = 1.75, 11.7, 7.2, 1.45
    places = {"air": (left, high, AIR, "air"), "life": (right, high, LIFE, "living things"), "soil": (left, low, SOIL, "soil"), "water": (right, low, WATER, "water")}
    for what, (x, y, ink, name) in places.items():
        c.rounded_rect(x - 1.5, y - 1.05, x + 1.5, y + 1.05, 0.16, color=ink, fill=tint(ink, 0.88), width=1.3, layer=BACK)
        sign(c, what, x, y + 0.3, 0.42)
        words(c, x, y - 0.6, name, color=ink)
        c.segment((6.72 + (0.95 if x > 6 else -0.95), 4.35 + (0.75 if y > 4 else -0.75)), (x + (-1.7 if x > 6 else 1.7), y + (-1.2 if y > 4 else 1.2)),
                  color="muted", width=0.8, dash="dashed")
    drop(c, 6.72, 4.15, 0.42)
    words(c, 6.72, 3.2, "Where to?")
    for q, p, x, y, n, name, pos in (
            ((left, high - 1.15), (left, low + 1.15), left - 0.5, 4.32, (7,), "", 0),
            ((left + 1.6, low), (right - 1.6, low), 0, 0, (), "", 0),
            ((right, low + 1.15), (right, high - 1.15), right + 0.5, 4.32, (), "", 0),
            ((right - 1.6, high), (left + 1.6, high), 0, 0, (), "", 0)):
        c.arrow(q, p, color=INK, width=1.6)
        for k in n:
            chapter(c, x, y, k)
    words(c, left + 0.2, 4.32, "rain", pos="right")
    chapter(c, 4.7, low + 0.45, 8)
    words(c, 5.08, low + 0.45, "fields and rivers", pos="right")
    chapter(c, 4.7, low - 0.45, 12)
    words(c, 5.08, low - 0.45, "ground water", pos="right")
    chapter(c, right + 0.5, 4.75, 9)
    words(c, right - 0.2, 4.75, "the tap", pos="left")
    chapter(c, right + 0.5, 3.95, 10)
    words(c, right - 0.2, 3.95, "fish", pos="left")
    chapter(c, 4.7, high + 0.45, 5)
    words(c, 5.08, high + 0.45, "smoke and exhaust", pos="right")
    chapter(c, 4.7, high - 0.45, 6)
    words(c, 5.08, high - 0.45, "greenhouse gases", pos="right")


@figure("e2-00-chapter-graph", size=(FULL, 3.55), kind="drawing",
        alt="Chapter 1 leads to Chapter 2 and to Chapter 3. Chapter 3 leads to 4, 5 and 6, the part of the air. Chapter 2 leads to the water, 7 to 9, and to the ground, 10 to 12. Chapter 13 stands free. The three parts lead to Chapter 14. Below, four rows of dots show which chapters each of the four ways takes.")
def chapter_graph(c):
    page(c, FULL, 3.55)
    parts = {"air": (AIR, (4, 5, 6), 7.95), "water": (WATER, (7, 8, 9), 6.0), "ground": (SOIL, (10, 11, 12), 4.05)}
    one, two, three = chapter(c, 0.75, 6.0, 1), chapter(c, 2.6, 5.05, 2), chapter(c, 2.6, 7.95, 3)
    words(c, 0.15, 5.4, "store", pos="right", size=FINE)
    words(c, 0.15, 5.05, "and flow", pos="right", size=FINE)
    words(c, 2.6, 4.45, NAMES[2], size=FINE)
    words(c, 2.6, 8.5, NAMES[3], size=FINE)
    link(c, one, two)
    link(c, one, three)
    last = chapter(c, 11.6, 6.0, 14)
    words(c, 11.95, 6.0, NAMES[14], pos="right", size=FINE)
    chapter(c, 11.6, 4.05, 13)
    words(c, 11.95, 4.05, NAMES[13], pos="right", size=FINE)
    words(c, 12.1, 3.5, "after any part", size=FINE)
    for name, (ink, chapters, y) in parts.items():
        c.rounded_rect(4.6, y - 0.86, 9.5, y + 0.86, 0.14, color=ink, fill=tint(ink, 0.9), width=1.0, layer=BACK)
        words(c, 9.35, y + 0.56, name, color=ink, pos="left")
        for k, n in enumerate(chapters):
            chapter(c, 5.0, y + 0.55 - 0.55 * k, n, r=0.25)
            words(c, 5.35, y + 0.55 - 0.55 * k, NAMES[n], pos="right", size=FINE)
        link(c, three if name == "air" else two, point(7.05, y, 4.9, 1.72))
        link(c, point(7.05, y, 4.9, 1.72), last)
    x = lambda n: 4.0 + 0.69 * (n - 1)
    for k, (name, ink, way) in enumerate(WAYS):
        y = 2.35 - 0.6 * k
        words(c, 0.15, y, name, pos="right", color=ink)
        c.segment((x(way[0]), y), (x(way[-1]), y), color=tint(ink, 0.5), width=1.6, layer=FILL)
        for n in range(1, 15):
            if n in way:
                chapter(c, x(n), y, n, r=0.24, color=ink)


@figure("e2-00-how-a-range-is-written", size=(FULL, 1.75), kind="graph",
        alt="A scale from 500 to 900 Tg a year with two bars. The upper bar goes from 553 to 586 with a dot at 575. The lower bar goes from 512 to 849 with a dot at 669.")
def a_range(c):
    page(c, FULL, 1.75)
    x = lambda v: 5.6 + (v - 500) / 400 * 7.3
    c.segment((x(500), 0.95), (x(900), 0.95), color=INK, width=1.0)
    for v in range(500, 901, 100):
        c.segment((x(v), 0.95), (x(v), 0.83), color=INK, width=0.9)
        words(c, x(v), 0.55, str(v))
    words(c, 2.6, 0.55, "Tg of methane a year")
    for y, (name, best, low, high) in zip((3.35, 1.85), RANGES, strict=True):
        assert low < best < high
        c.segment((x(low), y), (x(high), y), color=COMPUTED, width=2.4)
        for v in (low, high):
            c.segment((x(v), y - 0.13), (x(v), y + 0.13), color=COMPUTED, width=1.4)
        c.circle((x(best), y), 0.11, color=COMPUTED, fill=COMPUTED)
        words(c, x((low + high) / 2) if high - low > 100 else x(best), y + 0.5, rf"\textbf{{{best} [{low} to {high}]}}", color=COMPUTED)
        first, _, rest = name.partition(", ")
        words(c, 0.15, y + (0.22 if rest else 0), first + ("," if rest else ""), pos="right")
        if rest:
            words(c, 0.15, y - 0.24, rest, pos="right")


NICE = {"red-cabbage": "red cabbage", "coffee-filter": "coffee filters, white", "measuring-jug": "measuring jug", "pocket-scale": "pocket scale, 0.01 g",
        "safety-glasses": "safety glasses", "cloth": "white cotton cloth", "rain-water": "rain water", "syringe": "syringe, no needle", "hand-lens": "hand lens",
        "vinegar": "vinegar, 5 percent", "sand": "washed play sand", "cress-seeds": "cress seeds, for eating", "warm-water": "warm water", "paper": "paper",
        "phone": "phone with a barometer", "plastic-cup": "clear plastic cup"}


def largest(amounts):
    """The largest of the amounts, as words with one unit. The labs give litres and millilitres."""
    best = (0, "")
    for text in amounts:
        found = re.match(r"([\d.]+) (mL|L|g|pieces?)", text)
        if found:
            value = float(found[1]) * (1000 if found[2] == "L" else 1)
            best = max(best, (value, "" if found[2].startswith("piece") else " g" if found[2] == "g" else " mL"))
    return f"{best[0]:g}{best[1]}" if best[0] else ""


@figure("e2-00-kit-matrix", size=(FULL, 3.6), kind="drawing",
        alt="A table of the things of the ten home labs. Each row is one thing, each column one chapter, and a dot stands where the lab of the chapter uses the thing. Safety glasses have a dot in every column but that of Chapter 3. The last column has the largest amount for one time.")
def kit_matrix(c):
    page(c, FULL, 3.6)
    things = materials()
    chapters = sorted({n for used in things.values() for n in used})
    assert len(chapters) == 10
    order = sorted(things, key=lambda t: (-len(things[t]), t))
    x = lambda k: 4.75 + 0.67 * k
    step = 8.1 / len(order)
    for k, n in enumerate(chapters):
        chapter(c, x(k), 8.72, n, r=0.25)
    words(c, 13.3, 8.72, "at most", pos="left")
    for i, thing in enumerate(order):
        y = 8.1 - step * i
        if i % 2 == 0:
            c.polygon([(0.05, y - step / 2), (13.41, y - step / 2), (13.41, y + step / 2), (0.05, y + step / 2)], fill="#F3F4F6", color=None, layer=BACK)
        words(c, 0.2, y, NICE.get(thing, thing), pos="right")
        for k, n in enumerate(chapters):
            if n in things[thing]:
                c.circle((x(k), y), 0.12, color=COLOUR[n], fill=COLOUR[n])
        words(c, 13.3, y, largest(things[thing].values()), pos="left")


PLAN = [(1, 2, 3, 0, 4, 5, 6, 0, 7, 8, 9, 0, 10, 11, 12, 0, 13, 14), (1, 2, 0, 7, 9, 0, 10, 13, 0, 14), (1, 3, 0, 4, 6, 0, 14), (1, 3, 0, 5, 13, 0, 14)]


@figure("e2-00-week-plan", size=(FULL, 1.75), kind="drawing",
        alt="Four rows of boxes, one box for each week. The whole book takes 18 weeks with four free weeks. What is in my glass takes 10 weeks. The climate and the air of my street take 7 weeks each.")
def week_plan(c):
    page(c, FULL, 1.75)
    x = lambda w: 4.15 + 0.53 * (w - 1)
    words(c, 0.15, 4.0, "week", pos="right", color=GREY)
    for w in (1, 5, 10, 15, 18):
        words(c, x(w), 4.0, str(w), color=GREY)
    for k, ((name, ink, way), weeks) in enumerate(zip(WAYS, PLAN, strict=True)):
        assert tuple(n for n in weeks if n) == way
        y = 3.3 - 0.85 * k
        words(c, 0.15, y, name, pos="right", color=ink)
        for w, n in enumerate(weeks, 1):
            c.rounded_rect(x(w) - 0.24, y - 0.3, x(w) + 0.24, y + 0.3, 0.06, color=ink, fill=tint(ink, 0.85) if n else "white", width=0.8)
            if n:
                words(c, x(w), y, str(n), size=FINE)
