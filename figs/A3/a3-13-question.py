"""A3, Chapter 13, front page and Section 1: three views of a method, two rulers, three questions with their demands, the check."""

from _a3_13 import (
    ANALYTE,
    BLANK,
    DISTURB,
    FULL,
    GREY,
    INK,
    NARROW,
    PART,
    RIGHT,
    WRONG,
    bottle,
    card,
    figure,
    math,
    page,
    rect,
    switch,
    tint,
    words,
)


@figure("a3-13-three-views-validation", size=(FULL, 2.7), kind="three-views",
        alt="Three views. Left: a bottle of tonic water and the number 64.7 milligrams in a litre with a question mark. Middle: the method as a box with seven switches, and small curved marks at four of them. Right: a table of demands: no bias above 3, scatter up to 2, smallest amount 1, holds on a hot day.")
def views(c):
    page(c, FULL, 2.7)
    for x, t in ((2.0, "What you see"), (6.75, "The method inside"), (11.35, "What it has to do")):
        words(c, x, 6.45, rf"\textbf{{{t}}}")
    bottle(c, 1.1, 1.9, ANALYTE, 3.3, 1.25)
    c.arrow((1.95, 3.4), (2.55, 3.4), color=INK, width=1.2)
    words(c, 3.35, 3.6, "64.7", PART["number"])
    words(c, 3.35, 3.1, "mg/L", PART["number"])
    words(c, 3.35, 4.4, r"\Large\textbf{?}", WRONG)
    words(c, 2.0, 1.0, "a bottle and a number")
    card(c, 4.75, 1.65, 8.75, 5.75, PART["detector"], tint(PART["detector"], 0.92), 1.3)
    for k in range(7):
        x, y = 5.75 + 2.0 * (k % 2), 5.2 - 0.95 * (k // 2)
        x += 1.0 if k == 6 else 0
        loose = k in (1, 2, 5, 6)
        switch(c, x, y, not loose, DISTURB if loose else GREY, 0.9, 0.42)
        if loose:
            c.arc((x, y), 0.62, 25, 65, color=DISTURB, width=1.1)
            c.arc((x, y), 0.62, 205, 245, color=DISTURB, width=1.1)
    words(c, 6.75, 1.0, "seven switches, some turn")
    for k, (a, b) in enumerate((("bias", "at most 3"), ("scatter", "at most 2"), ("smallest", "1 mg/L"), ("hot day", "still good"))):
        y = 5.2 - 0.95 * k
        rect(c, 9.45, y - 0.18, 9.81, y + 0.18, "white", RIGHT, 1.2)
        words(c, 10.05, y, a, pos="right")
        words(c, 13.3, y, b, RIGHT, pos="left")
        if k < 3:
            c.segment((9.45, y - 0.47), (13.3, y - 0.47), color=tint(GREY, 0.6), width=0.5)
    words(c, 11.35, 1.0, "a list one can fail")


@figure("a3-13-good-for-what", size=(NARROW, 2.0), kind="drawing",
        alt="Left: a long tape measure lies along a field with grass and a fence; its marks are metres. Right: under a round lens a hair lies on a tiny scale with marks of a hundredth of a millimetre.")
def rulers(c):
    page(c, NARROW, 2.0)
    rect(c, 0.3, 1.9, 6.0, 3.9, tint("#15803D", 0.72))
    for k in range(9):
        x = 0.6 + 0.63 * k
        for d in (-0.1, 0, 0.1):
            c.segment((x, 2.35 + 0.35 * (k % 3)), (x + d, 2.65 + 0.35 * (k % 3)), color="#15803D", width=0.8)
    rect(c, 0.3, 1.3, 6.0, 1.7, "#FDE68A", INK, 0.8)
    for k in range(11):
        x = 0.45 + 0.54 * k
        c.segment((x, 1.7), (x, 1.7 - (0.25 if k % 5 == 0 else 0.14)), color=INK, width=0.7)
    words(c, 3.15, 0.85, "marks of a metre")
    words(c, 3.15, 4.45, "a field")
    x, y, r = 9.2, 2.65, 1.3
    c.circle((x, y), r, fill="white", color=PART["detector"], width=3.0)
    c.path([(x - 1.0, y + 0.72), (x - 0.35, y + 0.52), (x + 0.4, y + 0.66), (x + 1.05, y + 0.45)], color="#5B3A1E", width=6.0)
    c.segment((x - 1.1, y - 0.35), (x + 1.1, y - 0.35), color=INK, width=0.9)
    for k in range(12):
        u = x - 1.05 + 0.19 * k
        c.segment((u, y - 0.35), (u, y - 0.35 + (0.3 if k % 5 == 0 else 0.17)), color=INK, width=0.7)
    words(c, x, 0.85, "marks of 0.01 mm")
    words(c, x, 4.45, "a hair")


@figure("a3-13-question-to-demand", size=(FULL, 2.8), kind="graph",
        alt="Three cards. The inspector asks: is it under 83 milligrams in a litre? The drink has about 65, the distance is 18, and the demand is an uncertainty of at most 6. The maker asks: does A have 1 more than B? The demand is an uncertainty of the difference of at most 0.3. The guest asks: is there any quinine in the lemonade? The demand is a smallest amount, and a proof that it is quinine.")
def demands(c):
    page(c, FULL, 2.8)
    assert 83 - 65 == 18 and round(18 / 3) == 6 and round(1 / 3, 1) == 0.3
    for k, (who, ask, col) in enumerate((("the inspector", "Is it under 83 mg/L?", ANALYTE), ("the maker of B", "Has A 1 mg/L more?", DISTURB), ("the guest", "Is any quinine in it?", BLANK))):
        x = 0.15 + 4.45 * k
        card(c, x, 0.25, x + 4.25, 6.9, col, tint(col, 0.95))
        words(c, x + 2.12, 6.45, rf"\textbf{{{who}}}", col)
        words(c, x + 2.12, 5.85, ask)
        c.segment((x + 0.4, 3.9), (x + 3.9, 3.9), color=INK, width=0.9)
        if k == 0:
            u = [x + 0.4 + 3.5 * (v - 55) / 35 for v in (65, 83)]
            c.circle((u[0], 3.9), 0.13, fill=col, color=col, width=0.6)
            c.segment((u[1], 3.55), (u[1], 4.25), color=WRONG, width=1.8)
            c.segment((u[0], 4.45), (u[1], 4.45), color=INK, width=0.8, arrow="<->")
            words(c, sum(u) / 2, 4.8, "18")
            words(c, u[0], 3.35, "65", col)
            words(c, u[1], 3.25, "83", WRONG)
            say = ("uncertainty", "at most 6 mg/L")
        elif k == 1:
            u = [x + 1.55, x + 2.75]
            for v, s in zip(u, "BA", strict=True):
                c.circle((v, 3.9), 0.13, fill=col, color=col, width=0.6)
                words(c, v, 3.35, s, col)
            c.segment((u[0], 4.45), (u[1], 4.45), color=INK, width=0.8, arrow="<->")
            words(c, sum(u) / 2, 4.8, "1")
            say = ("uncertainty of A less B", "at most 0.3 mg/L")
        else:
            c.segment((x + 0.7, 3.6), (x + 0.7, 4.2), color=INK, width=1.2)
            words(c, x + 0.7, 3.3, "0")
            c.circle((x + 1.35, 3.9), 0.14, fill="white", color=col, width=1.4)
            words(c, x + 1.5, 4.55, "nothing, or a little?")
            say = ("a smallest amount, and", "a proof: it is quinine")
        c.segment((x + 0.3, 2.65), (x + 3.95, 2.65), color=tint(GREY, 0.5), width=0.6)
        words(c, x + 2.12, 2.15, "The demand:", "mutedtext", size="footnotesize")
        words(c, x + 2.12, 1.55, say[0], RIGHT)
        words(c, x + 2.12, 0.95, say[1], RIGHT)


@figure("a3-13-check-demand", size=(FULL, 2.45), kind="graph",
        alt="Three cards. Laboratory 1: does a well with about 20 milligrams of nitrate in a litre stay under 50? Demand: uncertainty at most 0.1 milligrams in a litre. Laboratory 2: is a drink with about 47 grams of sugar in a litre under 50? Demand: uncertainty at most 4 grams in a litre. Laboratory 3: do two juices differ by 6 milligrams of vitamin C in 100 millilitres? Demand: uncertainty of the difference at most 2 milligrams in 100 millilitres.")
def check(c):
    page(c, FULL, 2.45)
    assert math.isclose((50 - 20) / 3, 10) and math.isclose((50 - 47) / 3, 1) and math.isclose(6 / 3, 2)
    rows = (("a well", ("nitrate, about 20 mg/L", "Is it under 50 mg/L?"), ("uncertainty", "at most 0.1 mg/L")),
            ("a sweet drink", ("sugar, about 47 g/L", "Is it under 50 g/L?"), ("uncertainty", "at most 4 g/L")),
            ("two juices", ("vitamin C in 100 mL", "Do they differ by 6 mg?"), ("of the difference", "at most 2 mg")))
    for k, (name, ask, say) in enumerate(rows):
        x = 0.15 + 4.45 * k
        card(c, x, 0.25, x + 4.25, 6.05, GREY, "white")
        words(c, x + 2.12, 5.55, rf"\textbf{{{k + 1}: {name}}}")
        words(c, x + 2.12, 4.65, ask[0], ANALYTE)
        words(c, x + 2.12, 4.05, ask[1], ANALYTE)
        c.segment((x + 0.3, 3.2), (x + 3.95, 3.2), color=tint(GREY, 0.5), width=0.6)
        words(c, x + 2.12, 2.6, "The demand:", "mutedtext", size="footnotesize")
        words(c, x + 2.12, 1.8, say[0], RIGHT)
        words(c, x + 2.12, 1.2, say[1], RIGHT)
