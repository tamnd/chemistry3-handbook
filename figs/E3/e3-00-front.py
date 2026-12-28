"""The figures of the front matter of E3: a plate and what is on it, the graph of the chapters, three sentences and what they lack, the kit,
the four molecules of B1 and the plan of the weeks."""

import re

from _e3_00 import (
    BACK,
    COLOUR,
    FAT,
    FAT_LIGHT,
    FILL,
    FILL_LAYER,
    FINE,
    FOOD,
    FULL,
    GREY,
    INK,
    NAMES,
    PROTEIN,
    SUGAR,
    WATER,
    WAYS,
    card,
    chain,
    chapter,
    enzyme,
    figure,
    fold,
    hexagon,
    lines,
    materials,
    page,
    sign,
    table,
    tint,
    wave,
    way,
    words,
    zigzag,
)

PLATE = [("white bread", "white bread"), ("butter, salted", "butter"), ("ham, cooked", "ham"), ("cucumber, raw", "cucumber")]


@figure("e3-00-one-plate", size=(FULL, 2.75), kind="graph",
        alt="A plate with a slice of bread, a piece of butter, two slices of ham and slices of cucumber. Beside it four bars for 100 g of each. Bread: 36 g of water, 49 g of sugar and starch, 3 g of fat, 9 g of protein. Butter: 16 g of water and 81 g of fat. Ham: 70 g of water, 18 g of protein, 7 g of sugars and 2 g of fat. Cucumber: 95 g of water and 4 g of sugars.")
def one_plate(c):
    page(c, FULL, 2.75)
    x, y = 2.3, 3.75
    c.circle((x, y), 2.15, color=INK, fill="white", width=1.3)
    c.circle((x, y), 1.68, color=GREY, fill="#F9FAFB", width=0.7)
    c.rounded_rect(x - 1.25, y - 0.05, x + 0.1, y + 1.15, 0.2, color="#92400E", fill="#F3E2BE", width=1.6)
    c.rounded_rect(x + 0.42, y + 0.35, x + 1.12, y + 0.8, 0.05, color=FAT, fill=FAT_LIGHT, width=1.1)
    for dx, dy in ((-0.75, -0.75), (-0.35, -0.95)):
        c.circle((x + dx, y + dy), 0.48, color="#9F1239", fill="#FBCFE8", width=1.0)
    for dx, dy in ((0.55, -0.45), (0.95, -0.75), (0.55, -1.05)):
        c.circle((x + dx, y + dy), 0.3, color="#166534", fill="#DCFCE7", width=1.6)
    rows = {r["food"]: r for r in table("foods-composition", "foods.csv")}
    left, long = 6.65, 6.6
    for k, (food, name) in enumerate(PLATE):
        y = 6.1 - 1.32 * k
        words(c, left - 0.2, y, name, pos="left")
        c.rounded_rect(left, y - 0.36, left + long, y + 0.36, 0.02, color=None, fill="#D1D5DB", layer=BACK)
        at = left
        for what, column in (("water", "water"), ("sugar", "carbohydrate"), ("fat", "fat"), ("protein", "protein")):
            grams = float(rows[food][column])
            wide = long * grams / 100
            if wide > 0.02:
                c.polygon([(at, y - 0.36), (at + wide, y - 0.36), (at + wide, y + 0.36), (at, y + 0.36)], color=FOOD[what], fill=FILL[what], width=0.8, layer=FILL_LAYER)
            if wide > 1.3:
                sign(c, what, at + 0.32, y, 0.7)
                words(c, at + 0.62, y, f"{grams:.0f} g", pos="right", size=FINE)
            elif wide > 0.28:
                words(c, at + wide / 2, y, f"{grams:.0f} g" if wide > 0.7 else f"{grams:.0f}", size=FINE)
            at += wide
        c.polygon([(left, y - 0.36), (left + long, y - 0.36), (left + long, y + 0.36), (left, y + 0.36)], color=INK, width=0.8)
    for at, what, name in ((0.55, "water", "water"), (2.75, "sugar", "sugar and starch"), (6.9, "fat", "fat"), (9.1, "protein", "protein")):
        sign(c, what, at, 0.6, 1.0)
        words(c, at + 0.45, 0.6, name, pos="right")
    words(c, 13.25, 0.6, "in 100 g", pos="left", color=GREY)


LENT = {6: (5,), 11: (1, 5), 12: (4,), 13: (11,)}                       # the chapters that a later one leans on, plan of the volume, Section 3.1


@figure("e3-00-chapter-graph", size=(FULL, 3.55), kind="drawing",
        alt="Four boxes. What food is made of has Chapters 1 to 4. An arrow leads from it to What happens in the pan, 5 to 7, and one to What you see, smell and feel, 8 to 10. From the pan an arrow leads to Keeping and making, 11 to 14. Small numbers say that 6 leans on 5, 11 on 1 and 5, 12 on 4, and 13 on 11. Below, four rows of dots show the chapters of the four ways.")
def chapter_graph(c):
    page(c, FULL, 3.55)
    boxes = [("What food is made of", (1, 2, 3, 4), 0.1, 3.75, 4.35, 7.6), ("What happens in the pan", (5, 6, 7), 4.75, 8.55, 6.3, 8.9),
             ("What you see and smell", (8, 9, 10), 4.75, 8.55, 3.15, 5.75), ("Keeping and making", (11, 12, 13, 14), 9.55, 13.36, 4.35, 7.6)]
    for name, chapters, x0, x1, y0, y1 in boxes:
        ink = COLOUR[chapters[0]]
        c.rounded_rect(x0, y0, x1, y1, 0.14, color=ink, fill=tint(ink, 0.9), width=1.0, layer=BACK)
        words(c, (x0 + x1) / 2, y1 - 0.34, name, color=ink, size=FINE)
        for k, n in enumerate(chapters):
            y = y1 - 0.98 - 0.63 * k
            chapter(c, x0 + 0.42, y, n)
            words(c, x0 + 0.8, y, NAMES[n], pos="right", size=FINE)
            for i, m in enumerate(reversed(LENT.get(n, ()))):
                c.circle((x1 - 0.33 - 0.5 * i, y), 0.22, color=COLOUR[m], fill="white", width=1.1)
                words(c, x1 - 0.33 - 0.5 * i, y, str(m), color=COLOUR[m], size=FINE)
    way(c, (3.85, 6.6), (4.65, 7.3))
    way(c, (3.85, 5.3), (4.65, 4.6))
    way(c, (8.65, 7.3), (9.45, 6.6))
    x = lambda n: 4.0 + 0.69 * (n - 1)
    for k, (name, ink, path) in enumerate(WAYS):
        y = 2.35 - 0.6 * k
        words(c, 0.15, y, name, pos="right", color=ink)
        c.segment((x(path[0]), y), (x(path[-1]), y), color=tint(ink, 0.5), width=1.6, layer=FILL_LAYER)
        for n in path:
            chapter(c, x(n), y, n, r=0.24, color=ink)


THREE = [("How much?", ("An emulsifier keeps", "oil and water together."), ("1.2 g of it cover 100 mL of oil", "in drops of 1 µm, one layer thick."), WATER),
         ("How long?", ("The colour of red", "cabbage fades."), ("In one extract, in the light at 25 °C,", "half was gone after about 10 days."), PROTEIN),
         ("How warm?", ("Heat kills", r"\emph{Salmonella}."), ("In one fresh cheese a tenth is left", "after 4.5 min at 60 °C, 0.8 min at 70 °C."), SUGAR)]


@figure("e3-00-three-questions", size=(FULL, 2.6), kind="drawing",
        alt="Three rows. On the left a sentence, in the middle a question, on the right the sentence with its numbers. An emulsifier keeps oil and water together. How much? 1.2 g cover 100 mL of oil in drops of 1 micrometre. The colour of red cabbage fades. How long? In one extract, in the light at 25 degrees, half was gone after about 10 days. Heat kills Salmonella. How warm? In one fresh cheese a tenth is left after 4.5 minutes at 60 degrees and 0.8 minutes at 70 degrees.")
def three_questions(c):
    page(c, FULL, 2.6)
    for k, (question, before, after, ink) in enumerate(THREE):
        y = 5.5 - 2.15 * k
        card(c, 0.1, y - 0.85, 3.95, y + 0.85, fill="#F9FAFB", color=GREY)
        lines(c, 0.3, y + 0.24, before, 0.5)
        way(c, (4.05, y), (6.3, y), color=ink)
        words(c, 5.12, y + 0.36, rf"\textbf{{{question}}}", color=ink)
        card(c, 6.4, y - 0.85, 13.36, y + 0.85, color=ink)
        lines(c, 6.6, y + 0.24, after, 0.5)


NICE = {"red-cabbage": "red cabbage", "measuring-jug": "measuring jug", "pocket-scale": "pocket scale, 0.1 g", "safety-glasses": "safety glasses", "vinegar": "vinegar, 5 percent",
        "warm-water": "warm water, 50 °C or less", "water": "tap water", "plastic-cup": "clear plastic cups", "bread-in-a-bag": "bread, slices in bags", "baking-soda": "baking soda",
        "fruit": "an apple", "vegetable-oil": "vegetable oil", "paper": "paper, sheets", "gelatine": "gelatine powder", "pineapple": "pineapple, fresh and tin", "cucumber": "a cucumber",
        "salt": "table salt", "flour": "wheat flour"}


def largest(amounts):
    """The largest of the amounts, as words with one unit. The labs give litres and millilitres."""
    best = (0, "")
    for text in amounts:
        found = re.match(r"([\d.]+) (mL|L|g|pieces?)", text)
        if found:
            value = float(found[1]) * (1000 if found[2] == "L" else 1)
            best = max(best, (value, "" if found[2].startswith("piece") else " g" if found[2] == "g" else " mL"))
    return f"{best[0]:,g}{best[1]}" if best[0] else ""


@figure("e3-00-kit-matrix", size=(FULL, 3.6), kind="drawing",
        alt="A table of the things of the eight home labs. Each row is one thing, each column one of the seven chapters 1, 2, 3, 4, 6, 8 and 10, and a dot stands where a lab of the chapter uses the thing. The pocket scale has a dot in every column but 10, the safety glasses in every column but 2 and 3. The last column has the largest amount for one lab.")
def kit_matrix(c):
    page(c, FULL, 3.6)
    things = materials()
    del things["starch"]                                               # the starch of Chapter 4 comes out of the flour, nobody buys it
    chapters = sorted({n for used in things.values() for n in used})
    assert chapters == [1, 2, 3, 4, 6, 8, 10]
    assert set(things["pocket-scale"]) == {1, 2, 3, 4, 6, 8}
    assert set(things["safety-glasses"]) == {1, 4, 6, 8, 10}
    order = sorted(things, key=lambda t: (-len(things[t]), min(things[t]), t))
    x = lambda k: 5.55 + 0.86 * k
    step = 8.3 / len(order)
    for k, n in enumerate(chapters):
        chapter(c, x(k), 8.75, n, r=0.25)
    words(c, 13.3, 8.75, "at most", pos="left")
    for i, thing in enumerate(order):
        y = 8.2 - step * i
        if i % 2 == 0:
            c.polygon([(0.05, y - step / 2), (13.41, y - step / 2), (13.41, y + step / 2), (0.05, y + step / 2)], fill="#F3F4F6", color=None, layer=BACK)
        words(c, 0.2, y, NICE.get(thing, thing), pos="right", size=FINE)
        for k, n in enumerate(chapters):
            if n in things[thing]:
                c.circle((x(k), y), 0.12, color=COLOUR[n], fill=COLOUR[n])
        words(c, 13.3, y, largest([a for used in things[thing].values() for a in used]), pos="left", size=FINE)


def rings(c, x, y, n, r=0.27, gap=0.72):
    """A row of n sugar rings with a bond between each two."""
    for k in range(n - 1):
        c.segment((x + gap * k + r, y), (x + gap * (k + 1) - r, y), color=SUGAR, width=1.4)
    for k in range(n):
        hexagon(c, x + gap * k, y, r)


@figure("e3-00-four-molecules", size=(FULL, 3.3), kind="drawing",
        alt="Four boxes. Protein: a chain folded to a ball, an arrow with the word heat, and the same chain opened to a long wave. Enzyme: a round body with a pocket, and a small ring that fits into it. Sugar and starch: one ring, and a row of six rings with bonds between them. Lipids: a fat with three zigzag tails on a short bar, and a phospholipid with a round head in water and two tails in oil.")
def four_molecules(c):
    page(c, FULL, 3.3)
    for x0, y0, name, ink in ((0.1, 4.3, "a protein: a chain that folds", PROTEIN), (6.85, 4.3, "an enzyme: a protein with a pocket", PROTEIN), (0.1, 0.15, "sugar and starch: rings and rows", SUGAR),
                              (6.85, 0.15, "lipids: oily tails", FAT)):
        c.rounded_rect(x0, y0, x0 + 6.5, y0 + 3.9, 0.14, color=ink, fill="white", width=1.0, layer=BACK)
        words(c, x0 + 3.25, y0 + 3.5, rf"\textbf{{{name}}}", color=ink, size=FINE)
    c.circle((1.45, 6.2), 0.95, color=None, fill=FILL["protein"], layer=FILL_LAYER)
    chain(c, fold(1.45, 6.2, 0.95), width=1.6)
    words(c, 1.45, 4.75, "folded", size=FINE)
    way(c, (2.6, 6.2), (3.55, 6.2))
    words(c, 3.07, 6.55, "heat", size=FINE)
    chain(c, wave((3.8, 5.6), (6.3, 6.8), 0.3, 2.4))
    words(c, 5.0, 4.75, "open, the same chain", size=FINE)
    enzyme(c, 9.3, 6.1, 0.95, 0)
    hexagon(c, 10.0, 6.1, 0.26)
    words(c, 9.3, 4.75, "the enzyme", size=FINE)
    way(c, (11.35, 6.1), (10.45, 6.1), color=SUGAR)
    hexagon(c, 11.75, 6.1, 0.26)
    words(c, 11.75, 4.75, "its substrate", size=FINE)
    hexagon(c, 0.95, 1.95, 0.42)
    words(c, 0.95, 0.65, "glucose", size=FINE)
    rings(c, 2.45, 1.95, 6)
    words(c, 4.25, 0.65, "a piece of a chain of starch", size=FINE)
    c.segment((7.35, 2.95), (7.35, 1.25), color=INK, width=2.6)
    for y in (2.85, 2.1, 1.35):
        zigzag(c, 8.35, y, 1.9, 0.19, width=1.8)
    words(c, 8.3, 0.65, "a fat", size=FINE)
    c.rounded_rect(9.95, 2.42, 13.15, 3.3, 0.02, color=None, fill=FILL["water"], layer=BACK)
    c.rounded_rect(9.95, 1.0, 13.15, 2.42, 0.02, color=None, fill=FAT_LIGHT, layer=BACK)
    words(c, 13.05, 3.0, "water", pos="left", color=WATER, size=FINE)
    words(c, 13.05, 1.3, "oil", pos="left", color=FAT, size=FINE)
    for dx in (-0.13, 0.13):
        c.path([(11.2 + dx + (0.06 if k % 2 else -0.06), 2.45 - 0.125 * k) for k in range(11)], color=FAT, width=1.8)
    c.circle((11.2, 2.68), 0.26, color=INK, fill="white", width=1.2)
    words(c, 11.55, 0.65, "a phospholipid", size=FINE)


PLAN = [(1, 2, 3, 4, 0, 5, 6, 7, 0, 8, 9, 10, 0, 11, 12, 13, 0, 14), (1, 2, 4, 0, 5, 10, 0, 12), (1, 6, 0, 7, 11, 0, 12, 13), (1, 5, 0, 11, 13, 0, 14)]


@figure("e3-00-week-plan", size=(FULL, 1.75), kind="drawing",
        alt="Four rows of boxes, one box for each week. The whole book takes 18 weeks with four free weeks. The baker and why it goes bad take 8 weeks each, with two free weeks. What the news says takes 7 weeks.")
def week_plan(c):
    page(c, FULL, 1.75)
    x = lambda w: 4.15 + 0.53 * (w - 1)
    words(c, 0.15, 4.0, "week", pos="right", color=GREY)
    for w in (1, 5, 10, 15, 18):
        words(c, x(w), 4.0, str(w), color=GREY)
    for k, ((name, ink, path), weeks) in enumerate(zip(WAYS, PLAN, strict=True)):
        assert tuple(n for n in weeks if n) == path
        y = 3.3 - 0.85 * k
        words(c, 0.15, y, name, pos="right", color=ink)
        for w, n in enumerate(weeks, 1):
            c.rounded_rect(x(w) - 0.24, y - 0.3, x(w) + 0.24, y + 0.3, 0.06, color=ink, fill=tint(ink, 0.85) if n else "white", width=0.8)
            if n:
                words(c, x(w), y, str(n), size=FINE)
