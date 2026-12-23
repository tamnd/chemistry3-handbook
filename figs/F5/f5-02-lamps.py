"""F5, Chapter 2, Section 1: eight copies of the parser with one mistake each, and which tests turn which lamp red."""

from _f5_02 import (
    BAD, BADS, CHOSEN, FINE, GOOD, GOODS, LETTER, MATRIX, PAPER, RAW, STRUT, card, code, cross, is_red, lamp, lines, mass, page, parse, row,
    tick, tint, tt,
)

from chb.figlib import FILL, FULL, figure
from chb.figlib import chem as ch

SHORT = {"d": "first letter only", "g": "last digit only", "c": "no number after )", "h": "last atom only", "a": "second time wins",
         "f": "number of a hydrate", "b": "skips unknown signs", "e": "open bracket"}
TESTS = GOODS + BADS


@figure("f5-02-opening-green-lamps", size=(FULL, 2.15), kind="drawing",
        alt="One input, H2O, goes to eight boxes named a to h. Each box prints 18.015 and has a green lamp above it. Under the row stands: each of the eight has a mistake.")
def opening(c):
    page(c, FULL, 2.15)
    card(c, 5.5, 4.55, 7.9, 5.3, fill=PAPER, r=0.08)
    c.text((6.7, 4.92), tt("H2O"))
    for k, name in enumerate("abcdefgh"):
        x = 0.85 + 1.675 * k
        c.path([(6.7, 4.55), (6.7, 4.2), (x, 4.2)], color=RAW, width=1.0)
        c.arrow((x, 4.2), (x, 3.62), color=RAW, width=1.0)
        lamp(c, x, 3.3, False, word=False)
        card(c, x - 0.74, 1.15, x + 0.74, 2.9, color="ink", width=1.1)
        c.text((x, 2.4), STRUT + r"\textbf{" + name + "}")
        c.text((x, 1.65), tt("18.015"))
    assert all(f"{mass(parse('H2O', m)):.3f}" == "18.015" for m in range(1, 9))
    c.text((6.7, 0.5), STRUT + "Eight green lamps. Each of the eight copies has a mistake.", color=BAD)


@figure("f5-02-three-views-wrong-mass", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of one wrong mass. What you see: a balance with a white powder that shows 5.81 g. What the particles do: a hundred units were planned, and only 78 of the 100 dots are filled. What the symbols say: "
            "the wrong copy reads Ca(OH)2 as 1 Ca, 1 O and 2 H, with 58.093 in place of 74.092 gram per mole.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    wrong, right = mass(parse("Ca(OH)2", 4)), mass(parse("Ca(OH)2"))
    grams = 0.1 * wrong
    assert f"{grams:.2f}" == "5.81" and round(1000 * grams / right) == 78
    see.polygon([(1.2, 2.2), (8.8, 2.2), (8.3, 4.1), (1.7, 4.1)], fill="#D8DCE2", color="ink", width=1.0)
    see.polygon([(2.9, 2.55), (7.1, 2.55), (7.1, 3.7), (2.9, 3.7)], fill="white", color="ink", width=0.8)
    see.text((5, 3.12), tt("5.81 g"), size=FINE)
    see.segment((2.0, 4.45), (8.0, 4.45), color="ink", width=2.0)
    see.segment((5, 4.1), (5, 4.45), color="ink", width=2.0)
    see.path([(3.0, 4.5), (4.1, 5.5), (5.0, 5.9), (5.9, 5.5), (7.0, 4.5)], closed=True, color=RAW, width=0.9, fill="#F4F4F2")
    see.text((5, 7.4), STRUT + "wanted: 0.100 mol", size=FINE)
    see.text((5, 1.2), STRUT + "it looks right", size=FINE)
    for k in range(100):
        x, y = 1.4 + 0.8 * (k % 10), 7.6 - 0.56 * (k // 10)
        full = k < 78
        do.circle((x, y), 0.19, color=CHOSEN if full else BAD, width=0.8, fill=CHOSEN if full else "white")
    do.text((5, 1.55), STRUT + "78 units for 100 planned", size=FINE)
    symbols.label((5, 7.4), r"\mathrm{Ca(OH)_2}", pos="center")
    symbols.text((3.0, 5.9), STRUT + "right", size=FINE, color=GOOD)
    symbols.text((7.2, 5.9), STRUT + "wrong copy", size=FINE, color=BAD)
    for y, a, b in ((4.9, "Ca 1", "Ca 1"), (4.0, "O 2", "O 1"), (3.1, "H 2", "H 2"), (1.9, f"{right:.3f}", f"{wrong:.3f}")):
        symbols.text((3.0, y), STRUT + a, size=FINE)
        symbols.text((7.2, y), STRUT + b, size=FINE, color=BAD if a != b else "ink")
    symbols.segment((1.2, 2.5), (9.0, 2.5), color="ink", width=0.8)
    symbols.text((5, 0.95), STRUT + "in g/mol", size=FINE)


def table(c, marks, chosen=None, words=None, top=6.0, empty=False):
    """Nine tests in lines and eight mistakes in columns. marks says where a lamp is red."""
    x = [3.75 + 1.24 * k for k in range(8)]
    for k in range(8):
        c.text((x[k], top), STRUT + r"\textbf{" + str(k + 1) + "}")
    for i, text in enumerate(TESTS):
        y = top - 0.55 * (i + 1)
        on = chosen is None or text in chosen
        if i % 2 == 0:
            c.polygon([(0.05, y - 0.27), (13.1, y - 0.27), (13.1, y + 0.27), (0.05, y + 0.27)], fill="#F1F2F4", color=None, layer=FILL)
        if chosen is not None:
            c.polygon([(0.2, y - 0.14), (0.48, y - 0.14), (0.48, y + 0.14), (0.2, y + 0.14)], color="ink", width=0.9, fill=CHOSEN if on else "white")
        c.text((0.7, y), tt(text), pos="right", gap=0, color="ink" if on else RAW)
        for m in range(1, 9):
            if m in marks[text] and not empty:
                if on:
                    cross(c, x[m - 1], y, 0.14)
                else:
                    c.circle((x[m - 1], y), 0.06, color=RAW, fill=RAW)
            else:
                c.circle((x[m - 1], y), 0.02, color=RAW, fill=RAW)
    c.segment((0.05, top - 0.27), (13.1, top - 0.27), width=0.9)
    if words:
        for k in range(8):
            y = top - 0.55 * 10 - 0.25
            c.text((x[k], y), STRUT + words[k][0], size=FINE, color=words[k][1])
    return x


@figure("f5-02-tests-against-bugs", size=(FULL, 3.0), kind="drawing",
        alt="A table of nine tests and eight mistakes, with a cross where a lamp goes red. H2O has none. NaCl has mistake 1. C12H22O11 has 2. Ca(OH)2 has 1, 3 and 4. CH3COOH has 5. CuSO4 with 5 H2O has 1 and 6. "
            "Al2(SO4)3 has 1, 3 and 4. The bad input Water has 7, and Ca(OH2 with an open bracket has 8.")
def tests_against_bugs(c):
    page(c, FULL, 3.0)
    table(c, MATRIX, top=7.3)
    names = [f"{m} {SHORT[LETTER[m]]}" for m in range(1, 9)]
    for k, words in enumerate(names):
        c.text(((0.1, 3.4, 6.7, 10.4)[k % 4], 1.3 - 0.6 * (k // 4)), STRUT + words, pos="right", gap=0, size=FINE)
    c.text((0.7, 7.3), STRUT + "the mistake:", pos="right", gap=0)


CHOICE = ("H2O", "Ca(OH)2", "Water")


@figure("f5-02-pick-your-tests", size=(FULL, 2.75), kind="drawing",
        alt="The same table with a square before each test. Three tests are chosen: H2O, Ca(OH)2 and Water. They show the mistakes 1, 3, 4 and 7. The mistakes 2, 5, 6 and 8 get through.")
def pick(c):
    page(c, FULL, 2.75)
    seen = {m for t in CHOICE for m in MATRIX[t]}
    assert seen == {1, 3, 4, 7}
    table(c, MATRIX, chosen=CHOICE, words=[("seen", GOOD) if m in seen else ("missed", BAD) for m in range(1, 9)], top=6.6)
    c.text((0.7, 0.85), STRUT + "3 tests: 4 seen", pos="right", gap=0, size=FINE)


@figure("f5-02-smallest-input", size=(FULL, 2.2), kind="drawing",
        alt="A formula gets shorter in four steps, and the lamp of the wrong copy stays red: Al2(SO4)3, then Ca(OH)2, then (OH)2. The last step, OH2 with no bracket, is green. So the smallest input that fails is (OH)2.")
def smallest(c):
    page(c, FULL, 2.2)
    rows = [("Al2(SO4)3", "a long formula from a list of salts"), ("Ca(OH)2", "one metal ion less, short names"),
            ("(OH)2", "no metal at all: still red"), ("OH2", "no bracket: green")]
    for k, (text, words) in enumerate(rows):
        y = 4.85 - 1.05 * k
        red = is_red(text, 4)
        assert red == (k < 3)
        w = 0.19 * len(text) + 0.4
        card(c, 0.3, y - 0.34, 0.3 + w, y + 0.34, color=CHOSEN if k == 2 else "muted", fill=PAPER, r=0.06, width=1.8 if k == 2 else 0.8)
        row(c, 0.5, y, text)
        if k < 3:
            c.arrow((0.75, y - 0.36), (0.75, y - 0.7), color=RAW, width=1.2)
        lamp(c, 3.4, y, red)
        c.text((5.3, y), STRUT + words, pos="right", gap=0)
    lines(c, 0.3, 0.55, ["The third one is the smallest input that fails: it points at the number behind the bracket."], size=FINE)


@figure("f5-02-table-of-cases", size=(FULL, 2.35), kind="drawing",
        alt="Two parts of a test file. Above: four lines of data, each with a formula and the atoms that a person counted. Below: one loop that goes through them with parse, compare, and say what is wrong. An arrow goes back from the end of the loop to the next line.")
def cases(c):
    page(c, FULL, 2.35)
    low = code(c, 0.1, 5.75, ['"C12H22O11"    C 12  H 22  O 11', '"Ca(OH)2"      Ca 1  O 2   H 2', '"CH3COOH"      C 2   H 4   O 2',
                              '"CuSO4·5H2O"   Cu 1  S 1   O 9  H 10'], 7.4)
    lines(c, 7.9, 5.3, ["\\textbf{The data.} Each line is one test.", "A person counted the atoms with", "a pencil. A new test is a new line."])
    assert low > 2.9
    for k, words in enumerate(("take a line", "read the formula", "compare", "if not equal: say so")):
        x = 0.1 + 3.38 * k
        card(c, x, 1.15, x + 2.95, 2.05, color=CHOSEN, fill=tint(CHOSEN, 0.9), width=1.1)
        c.text((x + 1.475, 1.6), STRUT + words, size=FINE)
        if k:
            c.arrow((x - 0.42, 1.6), (x - 0.03, 1.6), width=1.3)
    c.path([(11.7, 1.15), (11.7, 0.75), (1.55, 0.75)], width=1.2, color=RAW)
    c.arrow((1.55, 0.75), (1.55, 1.12), width=1.2, color=RAW)
    c.text((6.7, 0.36), STRUT + "\\textbf{The loop.} It is written once, for four lines or for forty.", size=FINE)
    c.arrow((1.55, low - 0.05), (1.55, 2.1), color=CHOSEN, width=1.6)


@figure("f5-02-red-lamp-text", size=(FULL, 1.7), kind="drawing",
        alt="Two messages of a failed test. The poor one says: test failed. The good one says: Ca(OH)2, got Ca 1, H 2, O 1, want Ca 1, H 2, O 2. The good one names the input, what came out and what was wanted, and the eye goes to the O.")
def red_text(c):
    page(c, FULL, 1.75)
    a, b = parse("Ca(OH)2", 4), parse("Ca(OH)2")
    say = [" ".join(f"{s}:{x[s]}" for s in sorted(x)) for x in (a, b)]
    assert say == ["Ca:1 H:2 O:1", "Ca:1 H:2 O:2"]
    cross(c, 0.35, 3.75)
    c.text((0.75, 3.75), STRUT + "poor", pos="right", gap=0, color=BAD)
    code(c, 2.3, 4.1, ["test failed"], 8.6)
    tick(c, 0.35, 2.15)
    c.text((0.75, 2.15), STRUT + "good", pos="right", gap=0, color=GOOD)
    code(c, 2.3, 2.75, ["Ca(OH)2: got map[" + say[0] + "],", "        want map[" + say[1] + "]"], 8.6, marks={(0, 26, 28): BAD, (1, 26, 28): GOOD})
    lines(c, 11.1, 2.38, ["what came", "what was wanted"], step=0.5, size=FINE, color=RAW)
    c.text((3.15, 1.0), STRUT + "the input", size=FINE, color=RAW)
    c.text((7.7, 1.0), STRUT + "look here", size=FINE, color=BAD)


@figure("f5-02-check-which-test", size=(FULL, 1.75), kind="drawing",
        alt="Check question. A copy of the parser adds the numbers of two digits: it reads 12 as 1 plus 2, which is 3. Four tests are offered: A, H2O. B, C6H6. C, C2H5OH. D, C10H22.")
def check(c):
    page(c, FULL, 1.75)
    card(c, 0.1, 2.5, 13.3, 4.2, color=BAD, width=1.1)
    c.text((6.7, 3.75), STRUT + "The mistake: two digits are added. The number 12 is read as", size="")
    c.label((6.7, 3.0), r"1 + 2 = 3", pos="center")
    for k, text in enumerate(("H2O", "C6H6", "C2H5OH", "C10H22")):
        x = 0.1 + 3.38 * k
        card(c, x, 0.6, x + 3.06, 1.8, fill=PAPER, r=0.06)
        c.text((x + 0.4, 1.2), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        c.text((x + 1.75, 1.2), tt(text))


