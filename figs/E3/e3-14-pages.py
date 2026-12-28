"""E3, Chapter 14: the pages that a reader sees. Two front pages, the three views of vitamin C, the twelve sailors, the six questions, the
sheet of the last page, and the summary."""

from _e3_14 import (
    CALM,
    FULL,
    GREY,
    INK,
    MORE,
    PAPER,
    PROTEIN,
    SUGAR,
    WATER,
    arrow,
    bold,
    card,
    figure,
    grid,
    lines,
    math,
    molecules,
    orange,
    page,
    panel,
    person,
    record,
    tint,
    words,
)
from _e3 import coil

W = 2.54 * FULL


@figure("e3-14-opening-two-headlines", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two front pages of one newspaper. The first one, on Monday the 3rd, says that beans protect the heart. The second one, on Monday "
            "the 10th, says that beans harm the heart. Both have a small line below: a study has shown it. Two notes with question marks "
            "ask how many people and compared with what.")
def opening(c):
    page(c, FULL, 2.75)
    for x0, day, big, col in ((0.3, "Monday, the 3rd", ("BEANS PROTECT", "THE HEART"), CALM), (6.95, "Monday, the 10th", ("BEANS HARM", "THE HEART"), MORE)):
        c.polygon([(x0, 0.75), (x0 + 6.2, 0.75), (x0 + 6.2, 6.75), (x0, 6.75)], fill=PAPER, color=INK, width=1.2)
        words(c, x0 + 3.1, 6.35, r"\textit{The Morning Paper}")
        c.segment((x0 + 0.25, 6.02), (x0 + 5.95, 6.02), color=INK, width=0.9)
        words(c, x0 + 3.1, 5.72, day, color=GREY)
        c.segment((x0 + 0.25, 5.42), (x0 + 5.95, 5.42), color=INK, width=0.6)
        for k, t in enumerate(big):
            c.text((x0 + 3.1, 4.75 - 0.72 * k), bold(t), pos="center", gap=0, color=col, size="Large")
        words(c, x0 + 3.1, 3.4, "A study has shown it.")
        for k in range(5):
            for a, b in ((0.35, 2.95), (3.25, 5.85)):
                c.segment((x0 + a, 2.8 - 0.36 * k), (x0 + (b if k < 4 else b - 1.1), 2.8 - 0.36 * k), color="#C4C8CE", width=2.4)
    words(c, 3.4, 0.35, "How many people?", color=GREY)
    words(c, 10.05, 0.35, "Compared with what?", color=GREY)


@figure("e3-14-three-views-vitamin-c", size=(FULL, 3.0), aspect="auto", kind="three-views",
        alt="Three panels. Left, what you notice: two rows of blocks, gums and skin; with oranges the row is whole, after months "
            "without fresh food it has gaps. Middle, what the molecules do: an enzyme with an iron ion that has lost an electron, and a "
            "molecule of ascorbic acid that hands it one. Right, how we write it: iron three plus and one electron give iron two plus, "
            "and C6H8O6 becomes C6H6O6 with two hydrogen ions and two electrons.")
def three(c):
    page(c, FULL, 3.0)
    for x0, x1, t in ((0.1, 4.25, "what you notice"), (4.5, 8.95, "what the molecules do"), (9.2, 13.35, "how we write it")):
        panel(c, x0, 0.15, x1, 6.7)
        words(c, (x0 + x1) / 2, 7.1, bold(t))
    orange(c, 0.85, 5.55, 0.4)
    lines(c, 1.45, 5.55, ["with fresh food", "skin mends"], pos="right")
    for i in range(3):
        for j in range(6):
            for y0, gone in ((3.75, ()), (0.95, ((0, 2), (1, 2), (1, 3), (2, 4), (0, 0), (2, 1)))):
                x = 0.45 + 0.58 * j + (0.0 if i % 2 else 0.12)
                y = y0 + 0.34 * i
                if (i, j) not in gone:
                    c.polygon([(x, y), (x + 0.5, y), (x + 0.5, y + 0.28), (x, y + 0.28)], fill=tint(PROTEIN, 0.72), color=PROTEIN, width=0.9)
    lines(c, 2.17, 2.75, ["after months without", "wounds stay open"])
    c.circle((6.05, 4.35), 1.25, fill=tint(PROTEIN, 0.8), color=PROTEIN, width=1.4)
    words(c, 6.05, 5.95, "the enzyme")
    c.circle((6.05, 4.35), 0.5, fill="#D97706", color=INK, width=1.0)
    c.text((6.05, 4.35), r"$\mathrm{Fe^{3+}}$", pos="center", gap=0, color="white")
    molecules.skeletal(c, record("ascorbic-acid"), at=(6.3, 1.95), bond=0.5)
    arrow(c, (7.4, 2.75), (6.55, 3.85), INK, 2.0)
    c.text((7.4, 3.55), r"$\mathrm{e^-}$", pos="center", gap=0)
    words(c, 6.72, 0.5, "ascorbic acid")
    for k, t in enumerate((r"$\mathrm{Fe^{3+} + e^- \to Fe^{2+}}$", r"$\mathrm{C_6H_8O_6 \to}$", r"$\mathrm{C_6H_6O_6 + 2\,H^+ + 2\,e^-}$")):
        c.text((11.27, (5.6, 3.9, 3.3)[k]), t, pos="center", gap=0)
    lines(c, 11.27, 1.5, ["in 100 g of an orange", "53 mg, and that is", r"$1.8\times 10^{20}$ molecules"], leading=0.5)


@figure("e3-14-lind-twelve-sailors", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Six pairs of people side by side with the thing that each pair got each day: cider, drops of diluted sulfuric acid, vinegar, "
            "sea water, oranges and a lemon, a paste of spices. The pair with the fruit is marked with a frame. Under it stands: after six "
            "days one of the two was fit for work.")
def lind(c):
    page(c, FULL, 2.9)
    step = W / 6
    things = (("cider",), ("acid", "drops"), ("vinegar",), ("sea water",), ("oranges", "and lemons"), ("a paste", "of spices"))
    panel(c, 4 * step + 0.06, 0.95, 5 * step - 0.06, 6.95, SUGAR, 0.88, 1.6)
    for k, t in enumerate(things):
        x = (k + 0.5) * step
        good = k == 4
        for s in (-1, 1):
            person(c, x + 0.42 * s, 6.3, 0.25, tint(CALM, 0.55) if good else tint(GREY, 0.75), CALM if good else GREY, 1.2)
        if k == 0:
            c.polygon([(x - 0.35, 3.6), (x + 0.35, 3.6), (x + 0.42, 4.5), (x - 0.42, 4.5)], fill="#FDE68A", color=INK, width=1.1)
        elif k in (1, 2):
            c.polygon([(x - 0.3, 3.6), (x + 0.3, 3.6), (x + 0.3, 4.3), (x + 0.1, 4.5), (x + 0.1, 4.85), (x - 0.1, 4.85), (x - 0.1, 4.5), (x - 0.3, 4.3)], fill="#E5E7EB" if k == 1 else "#F3E3B3", color=INK, width=1.1)
        elif k == 3:
            c.polygon([(x - 0.35, 3.6), (x + 0.35, 3.6), (x + 0.42, 4.5), (x - 0.42, 4.5)], fill=tint(WATER, 0.6), color=INK, width=1.1)
        elif k == 4:
            orange(c, x - 0.38, 3.95, 0.32)
            orange(c, x + 0.4, 3.95, 0.32)
        else:
            c.polygon([(x + 0.45 * math.cos(a), 3.6 + 0.75 * math.sin(a)) for a in [math.pi * j / 16 for j in range(17)]], fill="#B08968", color=INK, width=1.1)
        lines(c, x, 2.6, t)
    lines(c, 4.5 * step, 1.45, ["best after", "six days"], color=CALM)
    words(c, W / 2, 0.45, "twelve sailors with scurvy, one food for all, one thing changed for each pair", color=GREY)


SIX = ("who?", "how many, how long?", "compared with what?", "how large?", "how measured, how often?", "who paid, who again?")


@figure("e3-14-six-on-one-page", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A table with the six questions and the answers for the trial with two diets. Who: 20 adults in a clinic. How many, how long: 20, two "
            "weeks for each diet. Compared with what: the same people with the other diet, a lot decided the order. How large: 508 plus or "
            "minus 106 kilocalories a day. How measured: the meals were handed out, so nobody had to remember. Who paid, who again: look it up in the paper, "
            "and wait for a second trial.")
def six(c):
    page(c, FULL, 3.1)
    answers = ("20 adults who stayed in a clinic", "20 people, two weeks for each diet", "the same people with the other diet; a lot for the order",
               r"508 $\pm$ 106 kcal a day, 0.9 $\pm$ 0.3 kg", "the meals were handed out, so nobody had to remember", "to look up, and to wait for the next trial")
    _, ys = grid(c, 0.15, 7.55, (4.55, 8.6), (0.8, *[1.03] * 6), CALM, GREY, 0.88)
    words(c, 0.35, ys[0], bold("the question"), pos="right")
    words(c, 4.8, ys[0], bold("the trial with two diets"), pos="right")
    for k in range(6):
        words(c, 0.35, ys[k + 1], f"{k + 1}. {SIX[k]}", pos="right")
        words(c, 4.8, ys[k + 1], answers[k], pos="right", color=GREY if k == 5 else INK)


@figure("e3-14-lab-three-predictions", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A sheet with three rows, jam, milk and apple, and four columns: number, comparison, uncertainty or limit, two sentences. In each "
            "row stands the unit of the number: no unit for the jam, seconds for the milk, times as fast for the apple. The other fields "
            "are empty.")
def sheet(c):
    page(c, FULL, 2.95)
    xs, ys = grid(c, 0.15, 7.2, (3.45, 2.4, 2.35, 2.35, 2.6), (1.0, 1.95, 1.95, 1.95), SUGAR, GREY, 0.86)
    for x, t in zip(xs[1:], (("number",), ("comparison",), ("uncertainty", "or limit"), ("two", "sentences")), strict=True):
        lines(c, x, ys[0], [bold(q) for q in t])
    x = 0.15
    for w in (3.45, 2.4, 2.35, 2.35):
        x += w
        c.segment((x, 0.35), (x, 7.2), color=GREY, width=0.6)
    for y, name, sub, unit in zip(ys[1:], ("the jam", "the milk", "the apple"), ("65 g sugar, 35 g water", "63 °C, then 72 °C", "6 °C, then 20 °C"), ("no unit", "seconds", "times as fast"), strict=True):
        words(c, 0.35, y + 0.35, bold(name), pos="right")
        words(c, 0.35, y - 0.25, sub, pos="right", color=GREY, size="footnotesize")
        c.segment((xs[1] - 0.95, y + 0.05), (xs[1] + 0.95, y + 0.05), color=INK, width=0.9)
        words(c, xs[1], y - 0.4, unit, color=GREY)
        for k in (0.45, -0.05, -0.55):
            c.segment((xs[4] - 1.1, y + k), (xs[4] + 1.1, y + k), color="#C4C8CE", width=0.9)


@figure("e3-14-summary-six-questions", size=(FULL, 3.45), aspect="auto", kind="drawing",
        alt="Six cards in two rows, one for each question, with an answer that one can use. Who: 4000 adults, no mice. How many, how long: "
            "for six years, 240 of them got ill. Compared with what: a lot decided. How large: 5 in place of 7 of 100. How measured: "
            "one question, named before the start. Who paid, who again: a public fund, and a second team found the same.")
def summary(c):
    page(c, FULL, 3.45)
    good = (("4000 adults,", "and no mice"), ("six years,", "240 of them got ill"), ("with the usual food,", "and a lot decided"),
            ("5 in place of 7", "of 100 got ill"), ("one question,", "named beforehand"), ("a public fund, and", "a second team agrees"))
    for k in range(6):
        i, j = k % 3, k // 3
        x0, y0 = 0.1 + 4.48 * i, 4.55 - 4.35 * j
        card(c, x0, y0, x0 + 4.25, y0 + 4.05, CALM, tint(CALM, 0.95), 1.2)
        c.circle((x0 + 0.5, y0 + 3.5), 0.3, fill=CALM, color=CALM, width=1.0)
        words(c, x0 + 0.5, y0 + 3.5, bold(str(k + 1)), color="white")
        q = (("who?",), ("how many,", "how long?"), ("compared", "with what?"), ("how large?",), ("how measured,", "how often?"), ("who paid,", "who again?"))[k]
        lines(c, x0 + 1.0, y0 + 3.3 if len(q) == 2 else y0 + 3.5, [bold(t) for t in q], pos="right")
        c.segment((x0 + 0.3, y0 + 2.5), (x0 + 3.95, y0 + 2.5), color=CALM, width=0.7)
        lines(c, x0 + 2.12, y0 + 1.35, good[k], leading=0.55)
