"""E1, Chapter 5, fig:tea-three-meanings. Four cups and three questions: taste, caffeine in 1 mL, caffeine in the serving."""

from _e1_05 import CAFFEINE, COFFEE, GREY, MILD, TEA, mug, page, quad, say, tint

from chb.figlib import FULL, figure

CUPS = (("espresso, 60 mL", 3, 80 / 60, "80 mg", COFFEE, 0.8), ("filter coffee, 200 mL", 2, 90 / 200, "90 mg", COFFEE, 1.2), ("black tea, 220 mL", 1, 50 / 220, "50 mg", TEA, 1.2),
        ("coffee without caffeine, 237 mL", 2, 15 / 237, "2 to 15 mg", MILD, 1.25))
assert [round(m, 2) for _, _, m, _, _, _ in CUPS] == [1.33, 0.45, 0.23, 0.06]


@figure("e1-05-strong-means-three-things", size=(FULL, 2.75), kind="graph",
        alt="A table with four cups. Taste: espresso three dots, filter coffee two, black tea one, coffee without caffeine two. Caffeine in one millilitre: 1.33, 0.45, 0.23 and at most "
            "0.06 mg. Caffeine in the serving: 80, 90, 50 and 2 to 15 mg.")
def meanings(c):
    page(c, FULL, 2.75)
    for x, a, b in ((6.7, "taste", "our judgement"), (9.35, "caffeine", "in 1 mL"), (12.0, "caffeine", "in the serving")):
        say(c, x, 6.6, a)
        say(c, x, 6.18, b, "mutedtext")
    for i, (name, taste, per, all_, colour, s) in enumerate(CUPS):
        y = 4.85 - 1.45 * i
        c.segment((0, y + 1.0), (13.4, y + 1.0), color="light", width=0.7)
        mug(c, 0.75, y - 0.3, 0.75 * s, 0.72 * s, 0.8, colour)
        a, _, b = name.partition(", ")
        say(c, 1.75, y + 0.32, a, pos="right")
        say(c, 1.75, y - 0.1, b, "mutedtext", "right")
        for k in range(3):
            c.circle((6.7 + 0.42 * (k - 1), y + 0.15), 0.13, color=GREY, width=0.8, fill=COFFEE if k < taste else "white")
        quad(c, 8.3, y - 0.15, 8.3 + 1.5 * per, y + 0.05, fill=tint(CAFFEINE, 0.35), colour=CAFFEINE, width=0.5)
        say(c, 8.3, y + 0.38, f"{per:.2f} mg" if i < 3 else "at most 0.06 mg", pos="right")
        say(c, 12.0, y + 0.15, all_ if i != 1 else r"\textbf{90 mg}")
