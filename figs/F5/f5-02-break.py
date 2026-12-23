"""F5, Chapter 2, Sections 4 and 5, the laboratory, the wrong ideas, the problems and the summary."""

import math
import re

from _f5_02 import (
    BAD, BADS, CHOSEN, FINE, GOOD, PAPER, PITCH, RAW, STRUT, card, code, cross, is_red, lamp, lines, mass, page, parse, row,
    tick, tint, tt,
)

from chb.figlib import FILL, FULL, figure

LONG = "Ca(CH3COO)2·10H2O"
# What `go run ./F5/cmd/02-plant` printed: caught changes of 24, for four sets of tests.
WORTH = (("water only", 1, 6), ("ten of a kind", 10, 6), ("six chosen", 6, 16), ("the six and five edges", 11, 23))


def nine(text):
    """The atoms of a formula when the reader of numbers counts with 9*n in place of 10*n."""
    total = {}
    for name, digits in re.findall(r"([A-Z][a-z]?)(\d*)", text):
        n = 0
        for ch in digits:
            n = 9 * n + int(ch)
        total[name] = total.get(name, 0) + (n if digits else 1)
    return total


@figure("f5-02-plant-a-bug", size=(FULL, 2.5), kind="drawing",
        alt="Four steps in a ring. One: change one sign, 10 times n becomes 9 times n. Two: run the tests. Three: look for red; the test of C12H22O11 is red and got 11 C, 20 H and 10 O. Four: put the sign back, and all lamps are green again.")
def plant(c):
    page(c, FULL, 2.5)
    wrong = nine("C12H22O11")
    assert wrong == {"C": 11, "H": 20, "O": 10} and nine("CH3COOH") == parse("CH3COOH") and nine("H2O") == parse("H2O")
    boxes = ((0.05, 3.45, "1", "Change one sign."), (7.05, 3.45, "2", "Run the tests."), (7.05, 0.1, "3", "Look for red."), (0.05, 0.1, "4", "Put it back, and run again."))
    for x, y, n, words in boxes:
        card(c, x, y, x + 6.25, y + 2.75, color=CHOSEN, width=1.1)
        c.circle((x + 0.5, y + 2.25), 0.3, color=CHOSEN, width=1.2, fill=tint(CHOSEN, 0.85))
        c.text((x + 0.5, y + 2.25), STRUT + n)
        c.text((x + 1.0, y + 2.25), STRUT + r"\textbf{" + words + "}", pos="right", gap=0)
    old, new = "n = 10*n + digit", "n = 9*n + digit"
    row(c, 0.6, 4.95, old, marks={4: GOOD, 5: GOOD})
    row(c, 0.6, 4.2, new, marks={4: BAD})
    c.arrow((4.6, 4.95), (4.6, 4.2), width=1.2)
    for k, name in enumerate(("CH3COOH", "Ca(OH)2", "C12H22O11")):
        lamp(c, 7.6, 5.1 - 0.62 * k, name == "C12H22O11", r=0.2, word=False)
        c.text((8.05, 5.1 - 0.62 * k), tt(name), pos="right", gap=0)
    row(c, 7.35, 1.55, "C12H22O11:")
    row(c, 7.35, 1.05, "got  C:11 H:20 O:10", color=BAD)
    row(c, 7.35, 0.55, "want C:12 H:22 O:11", color=GOOD)
    row(c, 0.6, 1.4, old, marks={4: GOOD, 5: GOOD})
    for k in range(3):
        lamp(c, 0.8 + 0.7 * k, 0.65, False, r=0.2, word=False)
    c.text((2.75, 0.65), STRUT + "all green", pos="right", gap=0, color=GOOD)
    for a, b in (((6.35, 4.8), (7.0, 4.8)), ((10.2, 3.4), (10.2, 2.9)), ((7.0, 1.45), (6.35, 1.45)), ((3.2, 2.9), (3.2, 3.4))):
        c.arrow(a, b, width=1.6)


@figure("f5-02-bug-that-survives", size=(FULL, 2.3), kind="drawing",
        alt="One sign is changed: r less than or equal to '9' becomes r less than '9'. The six chosen tests stay green. A new test with C8H9NO2 is red and prints: position 4, found 9, which is no element.")
def survives(c):
    page(c, FULL, 2.3)
    code(c, 0.05, 5.7, ["return '0' <= r && r <= '9'"], 6.2, marks={(0, 21, 22): GOOD})
    code(c, 7.1, 5.7, ["return '0' <= r && r <  '9'"], 6.2, marks={(0, 21, 22): BAD})
    c.arrow((6.35, 5.35), (7.0, 5.35), width=1.6)
    six = ("C12H22O11", "Ca(OH)2", "CH3COOH", "CuSO4·5H2O", "Water", "Ca(OH2")
    assert not any("9" in name for name in six)
    c.text((0.1, 4.35), STRUT + "The six chosen tests:", pos="right", gap=0)
    for k, name in enumerate(six):
        x, y = 0.4 + 4.45 * (k % 3), 3.65 - 0.65 * (k // 3)
        lamp(c, x, y, False, r=0.2, word=False)
        c.text((x + 0.4, y), tt(name), pos="right", gap=0)
    c.segment((0.1, 2.35), (13.2, 2.35), color=RAW, width=0.6)
    c.text((0.1, 1.8), STRUT + "One more test, with a 9 in it:", pos="right", gap=0)
    lamp(c, 0.4, 1.1, True, r=0.2, word=False)
    c.text((0.8, 1.1), tt("C8H9NO2"), pos="right", gap=0)
    assert "C8H9NO2"[3] == "9"
    row(c, 0.6, 0.45, 'position 4: found "9", which is no element', color=BAD)


@figure("f5-02-worth-of-a-test-set", size=(FULL, 2.35), kind="graph",
        alt="Bars: how many of 24 planted mistakes four sets of tests caught. Water only, 1 test: 6. Ten formulas of one kind, 10 tests: 6. Six chosen tests: 16. The six and five more at the edges, 11 tests: 23.")
def worth(c):
    page(c, FULL, 2.35)
    x0, unit = 5.4, 0.29
    for k, (name, tests, caught) in enumerate(WORTH):
        y = 4.9 - 1.05 * k
        c.text((x0 - 0.2, y), STRUT + name + (", 1 test" if tests == 1 else f", {tests} tests"), pos="left", gap=0)
        c.polygon([(x0, y - 0.32), (x0 + 24 * unit, y - 0.32), (x0 + 24 * unit, y + 0.32), (x0, y + 0.32)], color=RAW, width=0.6, layer=FILL)
        c.polygon([(x0, y - 0.32), (x0 + caught * unit, y - 0.32), (x0 + caught * unit, y + 0.32), (x0, y + 0.32)], fill=tint(CHOSEN, 0.35), color=CHOSEN, width=1.0, layer=FILL)
        c.text((x0 + 24 * unit + 0.2, y), STRUT + r"\textbf{" + str(caught) + "}", pos="right", gap=0)
    for v in range(0, 25, 6):
        x = x0 + v * unit
        c.segment((x, 1.35), (x, 1.22), width=0.9)
        c.text((x, 0.98), STRUT + str(v), size=FINE)
    c.segment((x0, 1.35), (x0 + 24 * unit, 1.35), width=0.9)
    c.text((x0 + 12 * unit, 0.45), STRUT + "planted mistakes that a lamp showed, of 24")


@figure("f5-02-check-survivor", size=(FULL, 1.7), kind="drawing",
        alt="Check question. The line that knows the two signs for the dot of a hydrate has lost its star. All tests are green. Four new tests are offered: A CuSO4 dot 5H2O, B CuSO4 star 5H2O, C Na2SO4 dot 10H2O, D Ca(OH)2. Which one turns red?")
def survivor(c):
    page(c, FULL, 1.7)
    code(c, 0.05, 4.2, ["return r == '·' || r == '*'"], 6.2, marks={(0, 16, 26): GOOD})
    code(c, 7.1, 4.2, ["return r == '·'"], 6.2)
    c.arrow((6.35, 3.85), (7.0, 3.85), width=1.6)
    c.text((0.1, 2.75), STRUT + "Which new test turns red?", pos="right", gap=0)
    for k, name in enumerate(("CuSO4·5H2O", "CuSO4*5H2O", "Na2SO4·10H2O", "Ca(OH)2")):
        x, y = 0.4 + 6.4 * (k % 2), 1.9 - 0.95 * (k // 2)
        c.text((x, y), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        c.text((x + 0.45, y), tt(name), pos="right", gap=0)


SHAPES = (("shape-1", 0.40, 171), ("shape-2", 0.25, 176), ("shape-3", 0.15, 173), ("shape-10", 0.10, 169), ("shape-11", 0.06, 178), ("shape-12", 0.04, 174))


@figure("f5-02-order-of-files", size=(FULL, 2.95), kind="drawing",
        alt="Six invented shapes of a molecule, listed as a person counts: 1, 2, 3, 10, 11, 12, each with its share. On the right the shift files in the order of a computer: 1, 10, 11, 12, 2, 3. Lines that join equal names cross. Paired by name the mean is 172.89. Paired by place it is 172.23.")
def files(c):
    page(c, FULL, 2.95)
    other = sorted(SHAPES)
    assert [s[0] for s in other] == ["shape-1", "shape-10", "shape-11", "shape-12", "shape-2", "shape-3"]
    by_name = sum(w * v for _, w, v in SHAPES)
    by_place = sum(s[1] * t[2] for s, t in zip(SHAPES, other, strict=True))
    assert f"{by_name:.2f} {by_place:.2f}" == "172.89 172.23" and abs(sum(s[1] for s in SHAPES) - 1) < 1e-12
    c.text((2.35, 7.1), STRUT + r"\textbf{shares}, as a person counts")
    c.text((10.7, 7.1), STRUT + r"\textbf{shifts}, as this computer lists")
    for k, (name, w, _) in enumerate(SHAPES):
        y = 6.35 - 0.75 * k
        card(c, 0.3, y - 0.3, 4.4, y + 0.3, fill=PAPER, r=0.05)
        c.text((0.5, y), tt(name), pos="right", gap=0)
        c.text((4.2, y), tt(f"{w:.2f}"), pos="left", gap=0)
        j = [s[0] for s in other].index(name)
        c.segment((4.45, y), (8.65, 6.35 - 0.75 * j), color=CHOSEN if j == k else BAD, width=1.4)
    for k, (name, _, v) in enumerate(other):
        y = 6.35 - 0.75 * k
        card(c, 8.7, y - 0.3, 12.8, y + 0.3, fill=PAPER, r=0.05)
        c.text((8.9, y), tt(name), pos="right", gap=0)
        c.text((12.6, y), tt(str(v)), pos="left", gap=0)
    tick(c, 0.55, 1.3)
    c.text((0.95, 1.3), STRUT + f"paired by name: the mean is {by_name:.2f} ppm", pos="right", gap=0, color=GOOD)
    cross(c, 0.55, 0.55)
    c.text((0.95, 0.55), STRUT + f"paired by place in the list: {by_place:.2f} ppm, and no message", pos="right", gap=0, color=BAD)


@figure("f5-02-sign-that-turned", size=(FULL, 2.6), kind="drawing",
        alt="Two columns of a table, I plus and I minus, go into a small program. On the right way they arrive as F plus and F minus. On the wrong way the two change places, and every difference changes its sign. Then a left-handed spiral stands where a right-handed one should be, as in a mirror.")
def sign(c):
    page(c, FULL, 2.6)
    for y, right in ((3.75, True), (0.4, False)):
        colour = GOOD if right else BAD
        for k, name in enumerate(("I^+", "I^-")):
            card(c, 0.1, y + 1.45 - 1.0 * k, 1.5, y + 2.15 - 1.0 * k, fill=PAPER, r=0.05)
            c.label((0.8, y + 1.8 - 1.0 * k), name, pos="center")
        for k, name in enumerate(("F^+", "F^-")):
            card(c, 4.2, y + 1.45 - 1.0 * k, 5.6, y + 2.15 - 1.0 * k, fill=PAPER, r=0.05)
            c.label((4.9, y + 1.8 - 1.0 * k), name, pos="center")
        for k in range(2):
            c.arrow((1.6, y + 1.8 - 1.0 * k), (4.1, y + 1.8 - 1.0 * (k if right else 1 - k)), color=colour, width=1.8)
        c.arrow((5.8, y + 1.3), (7.0, y + 1.3), width=1.4)
        s = 1 if right else -1
        for k in range(8):
            pts = [(7.4 + 0.42 * (k + t / 12), y + 1.3 + s * 0.75 * math.cos(math.pi * (k + t / 12))) for t in range(13)]
            c.path(pts, color=colour, width=2.6 if k % 2 == 0 else 0.9)
        c.text((11.1, y + 1.55), STRUT + ("the right hand" if right else "its mirror image"), pos="right", gap=0, color=colour, size=FINE)
        c.text((11.1, y + 1.05), STRUT + ("" if right else "no message"), pos="right", gap=0, color=colour, size=FINE)
    c.segment((0.1, 3.3), (13.2, 3.3), color=RAW, width=0.7, dash="dashed")


@figure("f5-02-where-a-test-would-stand", size=(FULL, 2.25), kind="drawing",
        alt="Two rows of boxes. Files, then pairs, then mean, then paper: the test stands between files and pairs and asks if the names are equal. Measured columns, then the small program, then the model, then paper: the test stands after the small program and asks if one known protein comes out with the right hand.")
def where(c):
    page(c, FULL, 2.25)
    for y, boxes, after, words in ((3.55, ("files", "pairs", "mean", "paper"), 1, "Do both names in each pair agree?"),
                                   (0.75, ("columns", "own program", "model", "paper"), 1, "Does a known case come out with the known hand?")):
        for k, name in enumerate(boxes):
            x = 0.05 + 3.55 * k
            card(c, x, y, x + 2.55, y + 0.85, fill=PAPER)
            c.text((x + 1.27, y + 0.42), STRUT + name)
            if k < 3:
                c.arrow((x + 2.62, y + 0.42), (x + 3.48, y + 0.42), width=1.4)
        x = 0.05 + 3.55 * after + 3.05
        c.segment((x, y + 0.1), (x, y + 1.35), color=GOOD, width=2.2)
        c.text((x, y + 1.62), STRUT + words, color=GOOD)


@figure("f5-02-lab-hunt-table", size=(FULL, 2.3), kind="drawing",
        alt="An empty table for the laboratory. The first column is for the test, then come eight narrow columns a to h, then a column for the right copy, which must stay green. The first line is filled in: H2O, green for all.")
def hunt_table(c):
    page(c, FULL, 2.3)
    top, h, xs = 5.5, 0.66, [0.05, 4.2] + [4.2 + 0.88 * k for k in range(1, 9)] + [13.3]
    for x in xs:
        c.segment((x, top), (x, top - 7 * h), width=0.7, color=RAW)
    for k in range(8):
        c.segment((xs[0], top - k * h), (xs[-1], top - k * h), width=1.2 if k in (0, 1, 7) else 0.6, color="ink" if k in (0, 1, 7) else RAW)
    heads = ["the test"] + list("abcdefgh") + ["right"]
    for k, name in enumerate(heads):
        c.text(((xs[k] + xs[k + 1]) / 2, top - h / 2), STRUT + r"\textbf{" + name + "}")
    c.text((0.25, top - 1.5 * h), tt("H2O"), pos="right", gap=0)
    for k in range(1, 10):
        lamp(c, (xs[k] + xs[k + 1]) / 2, top - 1.5 * h, False, r=0.18, word=False)
    c.text((6.7, 0.45), STRUT + "Put a cross where a lamp is red. The last column must stay green.")


@figure("f5-02-lab-one-red-lamp", size=(FULL, 1.95), kind="drawing",
        alt="The first red lamp of the laboratory. It belongs to the copy d. Its line has three marked parts: the input NaCl, what came, 26.018 with one C and one N, and what was wanted, 58.440 with one Cl and one Na.")
def one_red(c):
    page(c, FULL, 1.95)
    got, want = parse("NaCl", 1), parse("NaCl")
    assert f"{mass(got):.3f} {mass(want):.3f}" == "26.018 58.440" and got == {"N": 1, "C": 1}
    c.polygon([(0.05, 1.95), (13.3, 1.95), (13.3, 4.75), (0.05, 4.75)], fill=PAPER, color="muted", width=0.7, layer=FILL)
    row(c, 0.3, 4.3, "d RED")
    for y, a, b, colour in ((3.65, "    NaCl: ", "", CHOSEN), (3.0, "    got  ", "26.018 g/mol with map[C:1 N:1],", BAD), (2.35, "    want ", "58.440 g/mol with map[Cl:1 Na:1]", GOOD)):
        row(c, 0.3, y, a, color=CHOSEN if not b else "ink")
        row(c, 0.3 + len(a) * PITCH, y, b, color=colour)
    lamp(c, 12.0, 4.25, True, word=False)
    lines(c, 0.3, 1.3, ["Two letters went in as Na, and one letter N came out. The same happened to Cl.", "So look at the function that reads a symbol."], step=0.6)


@figure("f5-02-error-it-runs", size=(FULL, 2.0), kind="drawing",
        alt="Two columns. It runs: the program gives 58.093 for Ca(OH)2 without a message. It is right: a count by hand gives 74.092. Between them stands a sign for not equal.")
def runs(c):
    page(c, FULL, 2.0)
    wrong, right = mass(parse("Ca(OH)2", 4)), mass(parse("Ca(OH)2"))
    for x, colour, head, body, foot in ((0.05, BAD, "It runs.", f"{wrong:.3f}", "no message, no stop"), (7.25, GOOD, "It is right.", f"{right:.3f}", "1 Ca, 2 O, 2 H by hand")):
        card(c, x, 0.3, x + 6.0, 4.8, color=colour, width=1.3)
        c.text((x + 3.0, 4.2), STRUT + r"\textbf{" + head + "}", color=colour)
        card(c, x + 0.6, 1.55, x + 5.4, 3.55, fill=PAPER, r=0.06)
        c.text((x + 0.9, 3.05), tt("Ca(OH)2"), pos="right", gap=0)
        c.text((x + 0.9, 2.1), tt(body + " g/mol"), pos="right", gap=0)
        c.text((x + 3.0, 0.9), STRUT + foot)
    c.segment((6.4, 2.75), (6.9, 2.75), width=1.8)
    c.segment((6.4, 2.45), (6.9, 2.45), width=1.8)
    c.segment((6.45, 2.15), (6.85, 3.05), width=1.8, color=BAD)


@figure("f5-02-error-more-tests", size=(FULL, 2.35), kind="drawing",
        alt="Two sets of tests against the same 24 planted mistakes, drawn as dots. Ten formulas of one kind, H2O, CO2, NH3 and seven more like them, catch 6 of 24. Six chosen tests catch 16 of 24.")
def more(c):
    page(c, FULL, 2.35)
    for x, (_, tests, caught), head, body in ((0.05, WORTH[1], "ten formulas of one kind", ["H2O CO2 NH3 CH4 N2", "O2 SO2 SO3 N2O H2O2"]), (6.95, WORTH[2], "six chosen tests", ["C12H22O11 Ca(OH)2 CH3COOH", "CuSO4·5H2O Water Ca(OH2"])):
        card(c, x, 0.1, x + 6.35, 5.8, color=RAW)
        c.text((x + 3.17, 5.3), STRUT + r"\textbf{" + head + "}", color=CHOSEN)
        for k, words in enumerate(body):
            c.text((x + 3.17, 4.55 - 0.55 * k), tt(words), size=FINE)
        assert sum(len(w.split()) for w in body) == tests
        for k in range(24):
            xx, yy = x + 0.82 + 0.67 * (k % 8), 3.1 - 0.65 * (k // 8)
            on = k < caught
            c.circle((xx, yy), 0.22, color=GOOD if on else BAD, width=1.2, fill=tint(GOOD, 0.35) if on else "white")
            if not on:
                cross(c, xx, yy, 0.09)
        c.text((x + 3.17, 0.6), STRUT + f"{caught} of 24 mistakes caught")


@figure("f5-02-problem-read-test", size=(FULL, 1.75), kind="drawing",
        alt="A test function of seven lines. It reads NaCl and gives a red lamp when there is an error or when the number of different elements is not 2. It does not look at the names or at the counts.")
def read_test(c):
    page(c, FULL, 1.75)
    code(c, 0.05, 4.4, ["func TestSalt(t *testing.T) {", '    atoms, err := Parse("NaCl")', "    if err != nil || len(atoms) != 2 {", '        t.Errorf("NaCl: got %v and %v", atoms, err)', "    }", "}"], 13.2, step=0.6)


@figure("f5-02-answer-matrix", size=(FULL, 2.2), kind="drawing",
        alt="The table of the solution. Three tests and eight mistakes. Ca(CH3COO)2 dot 10H2O turns the mistakes 1 to 6 red. Water turns 7 red. Ca(OH2 turns 8 red. So three tests catch all eight.")
def answer(c):
    page(c, FULL, 2.2)
    tests = (LONG,) + BADS
    seen = {t: tuple(m for m in range(1, 9) if is_red(t, m)) for t in tests}
    assert seen == {LONG: (1, 2, 3, 4, 5, 6), "Water": (7,), "Ca(OH2": (8,)}
    x0, w, top, h = 4.5, 1.1, 5.3, 0.95
    for m in range(1, 9):
        c.text((x0 + (m - 0.5) * w, top - 0.4), STRUT + r"\textbf{" + str(m) + "}")
    c.text((0.1, top - 0.4), STRUT + r"\textbf{the test}", pos="right", gap=0)
    for k in range(5):
        y = top - (0.8 if k else 0) - h * max(k - 1, 0)
        c.segment((0.05, y), (x0 + 8 * w, y), width=0.8 if k > 1 else 1.2, color=RAW if k > 1 else "ink")
    for k, t in enumerate(tests):
        y = top - 0.8 - h * (k + 0.5)
        c.text((0.1, y), tt(t), pos="right", gap=0)
        for m in range(1, 9):
            x = x0 + (m - 0.5) * w
            if m in seen[t]:
                c.polygon([(x - 0.4, y - 0.36), (x + 0.4, y - 0.36), (x + 0.4, y + 0.36), (x - 0.4, y + 0.36)], fill=tint(BAD, 0.8), color=None, layer=FILL)
                cross(c, x, y, 0.16)
    c.text((x0 + 4 * w, 0.75), STRUT + "the mistakes; a cross is a red lamp", size=FINE)


@figure("f5-02-summary-tests", size=(FULL, 2.75), kind="drawing",
        alt="Five questions before you trust a number. One: which small input would come out wrong? Two: how near is near enough? Three: what must stay the same? Four: did a planted mistake turn a lamp red? Five: do the names of the data agree?")
def summary(c):
    page(c, FULL, 2.75)
    for k, (head, body) in enumerate((("Which small input would come out wrong?", "one test for each rule, one at each edge"),
                                      ("How near is near enough?", "a share of the wanted number, with a reason"),
                                      ("What must stay the same?", "atoms, charge, the sum of shares, a second way"),
                                      ("Did a planted mistake turn a lamp red?", "if not, one test is missing"),
                                      ("Do the names of the data agree?", "pair by name, never by place"))):
        y = 6.2 - 1.32 * k
        card(c, 0.05, y - 0.55, 13.3, y + 0.55, color=CHOSEN, width=1.0)
        c.circle((0.7, y), 0.33, color=CHOSEN, width=1.2, fill=tint(CHOSEN, 0.85))
        c.text((0.7, y), STRUT + str(k + 1))
        c.text((1.3, y + 0.24), STRUT + r"\textbf{" + head + "}", pos="right", gap=0)
        c.text((1.3, y - 0.25), STRUT + body, pos="right", gap=0, size=FINE)
