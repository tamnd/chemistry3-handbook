"""F5, Chapter 12: two records that differ, two witnesses or one, a value out of its row, and the joining of two lists."""

import csv
import os

from _f5_12 import BAD, CHOSEN, FINE, GOOD, LOST, PAPER, RAW, STRUT, Frame, box, card, cross, dot, head, lines, page, row, sheet, tick, tint

from chb.figlib import FULL, figure

HERE = os.path.dirname(os.path.abspath(__file__))


def samples(name):
    """The rows of one of the two lists of the chapter: (number, place, value)."""
    with open(os.path.join(HERE, "..", "..", "examples", "F5", "data", name), encoding="utf-8") as f:
        return [r for r in csv.reader(f) if not r[0].startswith("#") and r[0] != "sample"]


def store(c, x, y, w=1.7, color="ink", fill="#DBEAFE"):
    """A database as three discs seen from the side. (x, y) is the middle of its foot."""
    for j in range(3):
        c.rounded_rect(x - w / 2, y + 0.42 * j, x + w / 2, y + 0.42 * j + 0.36, 0.1, color=color, width=1.0, fill=fill)


@figure("f5-12-five-reasons", size=(FULL, 2.85), kind="drawing",
        alt="Five rows, each with a reason and two numbers that differ. The unit: water boils at 100 °C and at 373.15 K. The sign: ice melts, plus 6.01, and water freezes, minus 6.01 kilojoule per mole. The temperature: density of water 0.9999 at 1 °C and 0.9970 at 25 °C. The form: soda 105.99 "
            "without water and 286.14 with ten waters. A mistake: the mass of sugar 342.297 and 324.297. The first four rows have two ticks, the last one a tick and a cross.")
def five(c):
    page(c, FULL, 2.85)
    rows = (("the unit", "water boils", "100 °C", "373.15 K", True), ("the sign", "melting, freezing", r"$+6.01$ kJ/mol", r"$-6.01$ kJ/mol", True),
            ("the temperature", "density of water", "0.9999 at 1 °C", "0.9970 at 25 °C", True), ("the form", "soda, in g/mol", "105.99, dry", "286.14, with water", True),
            ("a mistake", "sugar, in g/mol", "342.297", "324.297", False))
    for k, (reason, what, a, b, good) in enumerate(rows):
        y = 6.4 - 1.36 * k
        colour = CHOSEN if good else BAD
        card(c, 0.05, y - 0.58, 13.41, y + 0.58, color="muted" if good else BAD, width=0.8 if good else 1.6)
        c.text((0.35, y), STRUT + reason, pos="right", gap=0, color=colour)
        c.text((3.3, y), STRUT + what, pos="right", gap=0, color=RAW)
        for x, words, fine in ((6.7, a, True), (10.0, b, good)):
            (tick if fine else cross)(c, x, y)
            c.text((x + 0.33, y), STRUT + words, pos="right", gap=0)


@figure("f5-12-check-disagree", size=(FULL, 1.55), kind="drawing",
        alt="Check question. Two records for the density of water. Record A: 0.9982, gram per cubic centimetre, at 20 °C. Record B: 992.2, kilogram per cubic metre, at 40 °C.")
def disagree(c):
    page(c, FULL, 1.55)
    for k, (letter, value, unit, at) in enumerate((("A", "0.9982", "g/cm³", "20 °C"), ("B", "992.2", "kg/m³", "40 °C"))):
        x0 = 0.05 + 6.78 * k
        card(c, x0, 0.1, x0 + 6.58, 3.8, fill="#FBFCFD")
        c.text((x0 + 0.35, 3.2), STRUT + r"\textbf{" + letter + "}", pos="right", gap=0, color=CHOSEN)
        c.text((x0 + 1.0, 3.2), STRUT + "density of water", pos="right", gap=0)
        c.text((x0 + 1.0, 2.1), STRUT + value, pos="right", gap=0, size="Large")
        c.text((x0 + 3.0, 2.1), STRUT + unit, pos="right", gap=0, size="large")
        c.text((x0 + 1.0, 1.05), STRUT + "at " + at, pos="right", gap=0, color=RAW)


@figure("f5-12-two-sources-one-paper", size=(FULL, 2.6), kind="drawing",
        alt="Two cases. At the left one paper, with arrows to two databases: one witness. At the right two papers, each with an arrow to its own database: two witnesses.")
def sources(c):
    page(c, FULL, 2.6)
    for k in range(2):
        x0, colour = 0.05 + 6.78 * k, LOST if k == 0 else GOOD
        card(c, x0, 0.1, x0 + 6.58, 6.45, color=colour, width=1.4)
        c.text((x0 + 3.29, 0.65), STRUT + ("one witness, who speaks twice" if k == 0 else "two witnesses"), color=colour)
        c.text((x0 + 0.3, 6.0), STRUT + ("one measurement" if k == 0 else "two measurements"), pos="right", gap=0, size=FINE, color=RAW)
        papers = (3.29,) if k == 0 else (1.7, 4.88)
        for x in papers:
            sheet(c, x0 + x - 0.7, 3.75, w=1.4, h=1.85)
        for j, x in enumerate((1.7, 4.88)):
            a = papers[0] if k == 0 else papers[j]
            c.arrow((x0 + a + (0 if k else 0.35 * (2 * j - 1)), 3.65), (x0 + x, 2.72), color=colour, width=1.6)
            store(c, x0 + x, 1.35)


@figure("f5-12-error-two-is-proof", size=(FULL, 2.3), kind="drawing",
        alt="A wrong idea and the fact. The idea: three pages say 80 and one says 78, so it is three against one. The fact: the three pages with 80 all go back to one paper, and the page with 78 goes back to another paper. So it is one against one. The numbers are invented.")
def proof(c):
    page(c, FULL, 2.3)
    head(c, 0.05, 0.1, 5.5, 5.7, "the idea", False)
    for k, value in enumerate(("80", "80", "80", "78")):
        x = 0.95 + 1.2 * k
        box(c, x - 0.48, 3.0, x + 0.48, 4.3, color="muted", fill=PAPER, width=0.9)
        c.text((x, 3.65), STRUT + value, size="large", color="ink" if value == "80" else CHOSEN)
    lines(c, 0.45, 2.15, ["Three against one,", "so it is 80."], step=0.62)
    head(c, 5.8, 0.1, 13.41, 5.7, "the fact", True)
    for k, value in enumerate(("80", "80", "80", "78")):
        x = 7.0 + 1.5 * k + (0.35 if k == 3 else 0)
        box(c, x - 0.48, 3.3, x + 0.48, 4.6, color="muted", fill=PAPER, width=0.9)
        c.text((x, 3.95), STRUT + value, size="large", color="ink" if value == "80" else CHOSEN)
        foot = 8.5 if k < 3 else x
        c.arrow((foot + (0.3 * (k - 1) if k < 3 else 0), 2.6), (x, 3.22), color=RAW, width=1.4)
    for x, value in ((8.5, "80"), (11.85, "78")):
        box(c, x - 0.95, 1.35, x + 0.95, 2.55, fill="white", width=1.1)
        c.text((x, 2.15), STRUT + "a paper", size=FINE, color=RAW)
        c.text((x, 1.7), STRUT + value)
    c.text((9.6, 0.65), STRUT + "One against one. (Invented numbers.)", color=GOOD)


@figure("f5-12-outlier-in-a-list", size=(FULL, 2.9), kind="graph",
        alt="The boiling points of twelve straight alkanes against the number of carbon atoms, from 111 kelvin for methane to 489 for dodecane. They lie on a curve that bends to the right. The value for nonane, an open ring at 432.8 kelvin, lies 9 kelvin above the true one. A small picture at the right has "
            "the steps from one to the next: 34.1 up to nonane and 14.4 after it, and its neighbours lie between 21 and 31.")
def outlier(c):
    page(c, FULL, 2.9)
    with open(os.path.join(HERE, "..", "..", "data", "O1", "families-nist", "extract", "boiling.csv"), encoding="utf-8") as f:
        true = [float(r["kelvin"]) for r in csv.DictReader(f) if r["family"] == "alkane"]
    seen = [*true[:8], 432.8, *true[9:]]
    assert len(true) == 12 and true[8] == 423.8
    f = Frame(c, 1.0, 1.25, 6.0, 5.2, (0, 13), (0, 500))
    f.bottom((1, 3, 5, 7, 9, 11), name="carbon atoms")
    f.left((0, 100, 200, 300, 400, 500), name="boiling point in K")
    c.path([f.at(n, t) for n, t in enumerate(true, 1)], color="muted", width=1.0)
    for n, t in enumerate(seen, 1):
        dot(c, f.at(n, t), 0.1, color=LOST if n == 9 else "ink", ring=n == 9)
    x, y = f.at(9, 432.8)
    c.text((x - 0.1, y + 0.42), STRUT + "432.8?", pos="left", gap=0, color=LOST)
    g = Frame(c, 8.2, 1.25, 5.1, 5.2, (0.4, 7.6), (0, 40))
    g.left((0, 10, 20, 30, 40), name="steps in K")
    for k in range(5, 11):
        step, x = seen[k] - seen[k - 1], k - 3.7
        bad = 8 in (k, k - 1)
        (x0, y0), (x1, y1) = g.at(x - 0.38, 0), g.at(x + 0.38, step)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(LOST if bad else RAW, 0.5), color=LOST if bad else RAW, width=1.0)
        c.text(((x0 + x1) / 2, y1 + 0.27), STRUT + f"{step:.1f}", size=FINE, color=LOST if bad else "ink")
        c.text(((x0 + x1) / 2, 0.89), STRUT + str(k + 1), size=FINE)
    c.text((10.75, 0.4), STRUT + "the step to this many carbon atoms")


@figure("f5-12-join-by-key", size=(FULL, 2.85), kind="drawing",
        alt="Two short lists joined in two ways. Each list has the samples W-02 and W-05, both from the bridge: chloride 33 and 27, temperature 11.9 and 10.8. Joined by the place, each line goes to both lines of the other list: four pairs, and two of them are false. Joined by the number, each line goes to one: "
            "two pairs.")
def join(c):
    page(c, FULL, 2.85)
    first = {r[0]: r for r in samples("12-chloride.csv")}
    second = {r[0]: r for r in samples("12-warmth.csv")}
    keys = ("W-02", "W-05")
    assert all(first[k][1] == second[k][1] == "bridge" for k in keys)
    for k in range(2):
        x0, colour = 0.05 + 6.78 * k, GOOD if k else BAD
        card(c, x0, 0.1, x0 + 6.58, 7.1, color=colour, width=1.4)
        (tick if k else cross)(c, x0 + 0.45, 6.6)
        c.text((x0 + 0.85, 6.6), STRUT + ("by the number of the sample" if k else "by the name of the place"), pos="right", gap=0, color=colour)
        for x, name in ((1.45, "mg/L"), (5.13, "°C")):
            c.text((x0 + x, 5.75), STRUT + ("chloride, " if x < 3 else "warmth, ") + name, size=FINE, color=RAW)
        ys = (4.7, 2.7)
        for y, key in zip(ys, keys, strict=True):
            for x, r in ((1.45, first[key]), (5.13, second[key])):
                box(c, x0 + x - 1.22, y - 0.68, x0 + x + 1.22, y + 0.68, color="muted", fill=PAPER, width=0.8)
                for i, words in enumerate(r[:2]):
                    c.text((x0 + x - 1.05, y + 0.32 - 0.64 * i), STRUT + words, pos="right", gap=0, color=CHOSEN if i == 1 - k else RAW)
                c.text((x0 + x + 1.05, y), STRUT + r[2], pos="left", gap=0)
        for i in range(2):
            for j in range(2):
                if i == j or k == 0:
                    c.segment((x0 + 2.72, ys[i]), (x0 + 3.86, ys[j]), color=GOOD if i == j else BAD, width=1.8, dash="solid" if i == j else "dashed")
        lines(c, x0 + 0.45, 1.35, ["2 pairs, and each is true"] if k else ["4 pairs, and 2 of them", "never existed"], step=0.55, color=colour)


@figure("f5-12-rows-that-vanish", size=(FULL, 2.35), kind="drawing",
        alt="Two lists of fifty lines each. 47 small squares of the first list are joined to 47 squares of the second. Three squares of each list are left over: W-07, W-23 and W-41 in the first, and W-7, W23 and w-41 in the second. The samples are invented.")
def vanish(c):
    page(c, FULL, 2.35)
    a, b = {r[0] for r in samples("12-chloride.csv")}, {r[0] for r in samples("12-warmth.csv")}
    assert (len(a), len(b), len(a & b)) == (50, 50, 47)
    for y, name in ((4.6, "first list, 50"), (2.35, "second list, 50")):
        c.text((0.1, y), STRUT + name, pos="right", gap=0)
        for k in range(47):
            x = 3.2 + 0.2 * k * 0.72
            c.polygon([(x, y - 0.22), (x + 0.11, y - 0.22), (x + 0.11, y + 0.22), (x, y + 0.22)], fill=GOOD, color=None)
    for k in range(47):
        x = 3.255 + 0.144 * k
        c.segment((x, 4.33), (x, 2.62), color=tint(GOOD, 0.4), width=0.7)
    c.text((6.55, 5.35), STRUT + "47 pairs", color=GOOD)
    pairs = (("W-07", "W-7"), ("W-23", "W23"), ("W-41", "w-41"))
    assert {p for p, _ in pairs} == a - b and {q for _, q in pairs} == b - a
    for k, (p, q) in enumerate(pairs):
        x = 10.62 + 1.12 * k
        for y, words in ((4.6, p), (2.35, q)):
            box(c, x - 0.52, y - 0.35, x + 0.52, y + 0.35, color=LOST, fill=tint(LOST, 0.85), width=1.2)
            row(c, x - 0.095 * len(words), y, words, color=LOST)
        cross(c, x, 3.48, r=0.14, color=LOST)
    c.text((11.74, 5.35), STRUT + "3 and 3 alone", color=LOST)
    c.text((6.73, 1.15), STRUT + "Without a word from the program, you would see 47 good lines and miss nothing.", color=RAW)


@figure("f5-12-licence-of-a-number", size=(FULL, 2.3), kind="drawing",
        alt="Three cards. One number, 129.171 cubic ångström: a fact, name its source. One picture or text: it belongs to its maker, look for the licence. A whole collection, drawn as a pile of cards: often protected as a whole, read the licence before you copy it.")
def licence(c):
    page(c, FULL, 2.3)
    cards = (("one number", ["a fact:", "name the source"]), ("a picture, a text", ["it has a maker:", "look for the licence"]), ("a whole collection", ["read the licence", "before you copy it"]))
    for k, (name, words) in enumerate(cards):
        x0 = 0.05 + 4.53 * k
        card(c, x0, 0.1, x0 + 4.3, 5.7, fill="#FBFCFD")
        x = x0 + 2.15
        c.text((x, 5.2), STRUT + name, color=CHOSEN)
        for i, w in enumerate(words):
            c.text((x, 1.35 - 0.6 * i), STRUT + w)
        if k == 0:
            c.text((x, 3.3), STRUT + "129.171 Å³", size="Large")
        elif k == 1:
            box(c, x - 1.3, 2.3, x + 1.3, 4.5, fill="#EFF6FF", width=1.2)
            c.polygon([(x - 1.2, 2.4), (x - 0.4, 3.6), (x + 0.1, 2.9), (x + 0.6, 3.9), (x + 1.2, 2.4)], fill="#94A3B8", color="ink", width=0.8)
            c.circle((x - 0.75, 4.05), 0.2, color="ink", width=0.8, fill="#FDE68A")
        else:
            for j in range(6):
                box(c, x - 1.35 + 0.17 * j, 2.95 - 0.13 * j, x + 0.5 + 0.17 * j, 4.5 - 0.13 * j, fill=PAPER, width=0.9)
            for i in range(3):
                c.segment((x - 0.3, 3.45 - 0.35 * i), (x + 1.1 - 0.3 * (i % 2), 3.45 - 0.35 * i), color="muted", width=1.2)
