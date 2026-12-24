"""F5, Chapter 12: the sum behind the last digit, what it notices and what it does not."""

from _f5_12 import BAD, CHOSEN, GOOD, LOST, PAPER, RAW, STRUT, box, cross, head, last_digit, lines, page, places, row, strip, tick, tint

from chb.figlib import FULL, figure, table

WATER = "7732-18-5"
# The names and the numbers of the problem. Two of them have two neighbours in the wrong order.
TWELVE = (("water", "7732-18-5"), ("salt", "7647-14-5"), ("sugar", "57-05-1"), ("baking soda", "144-55-8"), ("washing soda", "497-19-8"), ("chalk", "471-43-1"),
          ("glycerol", "56-81-5"), ("citric acid", "77-92-9"), ("urea", "57-13-6"), ("acetic acid", "64-19-7"), ("caffeine", "58-08-2"), ("quartz", "14808-60-7"))


@figure("f5-12-check-digit-sum", size=(FULL, 2.25), kind="drawing",
        alt="The digits 7, 7, 3, 2, 1, 8 in six boxes, with the places 6, 5, 4, 3, 2, 1 above them. Under each box is the product: 42, 35, 12, 6, 2, 8. The sum is 105. Its last digit 5 is the same as the last digit of the number, which stands in a seventh box.")
def total(c):
    page(c, FULL, 2.25)
    digits = WATER.replace("-", "")[:6]
    x0, w = 2.6, 1.15
    mids = strip(c, x0, 3.1, digits, w=w, h=0.95, size="large")
    for (x, _), (p, d) in zip(mids, places(digits), strict=True):
        c.text((x, 4.45), STRUT + rf"$\times\,{p}$", color=CHOSEN)
        c.arrow((x, 2.95), (x, 2.4), color="muted", width=1.2)
        c.text((x, 2.0), STRUT + str(p * d), color="ink")
    for k in range(5):
        c.text(((mids[k][0] + mids[k + 1][0]) / 2, 2.0), STRUT + "$+$", color=RAW)
    for y, words, colour in ((4.45, "the place", CHOSEN), (3.57, "the digit", "ink"), (2.0, "the product", "ink")):
        c.text((0.1, y), STRUT + words, pos="right", gap=0, color=colour)
    c.text((mids[-1][0] + 0.75, 2.0), STRUT + "$= 105$", pos="right", gap=0, size="large")
    c.text((6.0, 5.15), STRUT + "count the places from the right", color=RAW)
    strip(c, 11.75, 3.1, "5", w=w, h=0.95, fills={0: tint(GOOD, 0.8)}, size="large")
    c.text((12.32, 4.45), STRUT + "the last one", color=GOOD)
    c.arrow((11.35, 2.3), (12.1, 2.98), color=GOOD, width=1.6)
    c.text((6.73, 0.7), STRUT + "The sum ends in 5, and the number ends in 5. They agree.", color=GOOD)
    assert last_digit(WATER) == (105, 5, 5)


@figure("f5-12-swap-two-digits", size=(FULL, 2.35), kind="drawing",
        alt="The number of water in its boxes, three times. As it is: the sum is 105 and the last digit 5 agrees. The digits 1 and 8 swapped: the sum is 112, a 2 is needed and a 5 stands there. The digit 1 typed as a 6: the sum is 115, the last digit 5 agrees, and "
            "nobody notices.")
def swap(c):
    page(c, FULL, 2.35)
    for k, (number, what, marks) in enumerate((("7732-18-5", "as it is", ()), ("7732-81-5", "1 and 8 changed places", (5, 6)), ("7732-68-5", "a 6 in place of the 1", (5,)))):
        y = 4.3 - 1.85 * k
        s, need, end = last_digit(number)
        good = need == end
        fool = good and k == 2
        strip(c, 0.15, y, number, w=0.6, h=0.85, fills={i: tint(CHOSEN, 0.75) for i in marks})
        c.text((0.15, y + 1.18), STRUT + what, pos="right", gap=0, color=CHOSEN if marks else RAW)
        c.text((6.0, y + 0.42), STRUT + f"the sum is {s}", pos="right", gap=0)
        (tick if good else cross)(c, 9.0, y + 0.42, color=BAD if not good else (LOST if fool else GOOD))
        words = [f"needs a {need}, has a {end}"] if not good else (["it agrees,", "and it is wrong"] if fool else ["it agrees"])
        lines(c, 9.5, y + 0.42 + 0.25 * (len(words) - 1), words, step=0.5, color=BAD if not good else (LOST if fool else GOOD))
    assert last_digit("7732-68-5") == (115, 5, 5)


@figure("f5-12-error-database-knows", size=(FULL, 2.3), kind="drawing",
        alt="A wrong idea and the fact, each with a table of two lines. The idea: a database is checked, so its lines are true. The fact: the lines water 7647-14-5 and salt 7732-18-5 have the wrong numbers for each other. Both last digits agree, "
            "and still both lines are wrong.")
def knows(c):
    page(c, FULL, 2.3)
    head(c, 0.05, 0.1, 5.2, 5.7, "the idea", False)
    lines(c, 0.4, 4.35, ["It stands in a database.", "A computer has checked", "every line.", "So it is true."], step=0.62)
    head(c, 5.5, 0.1, 13.41, 5.7, "the fact", True)
    for k, (name, number) in enumerate((("water", "7647-14-5"), ("salt", "7732-18-5"))):
        y = 4.2 - 0.8 * k
        box(c, 5.9, y - 0.33, 10.0, y + 0.33, color="muted", fill=PAPER, width=0.7)
        c.text((6.1, y), STRUT + name, pos="right", gap=0)
        row(c, 7.75, y, number)
        assert last_digit(number)[1] == last_digit(number)[2]
        c.text((10.3, y), STRUT + "the sum agrees", pos="right", gap=0, color=GOOD)
    lines(c, 5.9, 2.35, ["The sum hears a slip of the fingers.", "It does not hear that the two lines", "have each other's numbers."], step=0.6)


@figure("f5-12-problem-list-of-twelve", size=(4.4, 2.75), kind="drawing",
        alt="A list for a problem with twelve lines. Water 7732-18-5, salt 7647-14-5, sugar 57-05-1, baking soda 144-55-8, washing soda 497-19-8, chalk 471-43-1, glycerol 56-81-5, citric acid 77-92-9, urea 57-13-6, acetic acid 64-19-7, caffeine 58-08-2, quartz 14808-60-7.")
def twelve(c):
    page(c, 4.4, 2.75)
    wrong = [name for name, number in TWELVE if last_digit(number)[1] != last_digit(number)[2]]
    assert wrong == ["sugar", "chalk"]
    for side in (0, 1):
        part = TWELVE[6 * side:6 * side + 6]
        rows = [[str(6 * side + k + 1), STRUT + name, rf"\texttt{{{number}}}".replace("-", r"\char45{}")] for k, (name, number) in enumerate(part)]
        table.Table(c, rows, widths=[0.6, 2.2, 2.4], height=1.05, at=(0.02 + 5.6 * side, 6.7), align=["center", "left", "left"], pad=0.1)
