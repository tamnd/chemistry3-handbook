"""F6, Chapter 6, fig:atw-rulers. Four weights of 1814 on three rulers with equal lengths for equal ratios."""

from _f6_06 import ATOM, FULL, GREY, INK, SOURCE, ball, box, figure, math, page, say


HUNDRED = {"O": 100.0, "H": 6.636, "C": 75.1, "S": 201.0}
RULERS = (("oxygen = 100", 1.0), ("oxygen = 16", 0.16), ("hydrogen = 1", 1 / 6.636))
assert [round(v * 0.16, 2) for v in HUNDRED.values()] == [16.0, 1.06, 12.02, 32.16] and [round(v / 6.636, 1) for v in HUNDRED.values()] == [15.1, 1.0, 11.3, 30.3]


@figure("f6-06-problem-sulfur-scale", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three rulers, one under the other. Four upright lines go through all of them, for hydrogen, carbon, oxygen and sulfur. "
            "On the first ruler, oxygen as 100, the numbers are 6.636, 75.1, 100 and 201.0. On the second one, oxygen as 16, "
            "only 16 is written, and on the third one, hydrogen as 1, only 1 is written; the other places have a question mark.")
def problem_sulfur_scale(c):
    page(c, FULL, 2.5)
    X = lambda v: 4.0 + 8.7 * math.log(v / 5) / math.log(250 / 5)
    for name, v in HUNDRED.items():
        c.segment((X(v), 0.35), (X(v), 5.3), color=ATOM[name], width=1.2, dash="dashed")
        ball(c, X(v), 5.7, name, 0.3)
    for k, (words, factor) in enumerate(RULERS):
        y = 4.2 - 1.65 * k
        say(c, 0.1, y, words, pos="right", color=INK)
        c.rounded_rect(3.3, y - 0.32, 13.3, y + 0.32, 0.06, color=GREY, width=0.9, fill="#FBF3DF")
        for decade in (0.1, 1, 10, 100):
            for n in range(1, 10):
                v = n * decade / factor
                if 4.2 <= v <= 260:
                    c.segment((X(v), y + 0.32), (X(v), y + (0.08 if n == 1 else 0.2)), color=INK, width=0.9 if n == 1 else 0.6)
        for name, v in HUNDRED.items():
            known = k == 0 or (k == 1 and name == "O") or (k == 2 and name == "H")
            number = f"{v:g}" if k == 0 and name != "S" else "201.0" if k == 0 else f"{v * factor:.0f}"
            box(c, X(v) - 0.4, y - 0.83, X(v) + 0.4, y - 0.37, "white", None)
            say(c, X(v), y - 0.6, number if known else "?", pos="center", color=SOURCE if known else GREY)
