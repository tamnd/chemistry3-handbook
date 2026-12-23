"""F5, Chapter 1, Section 5: what a message must have in it, and the idea that a program knows chemistry."""

from _f5_01 import BAD, GOOD, PAPER, RAW, STRUT, card, cross, lines, mass, page, row, strip, tick, tint

from chb.figlib import FULL, figure


@figure("f5-01-three-messages", size=(FULL, 2.3), kind="drawing",
        alt="Three messages for the same input NaCL, and what each one tells. Error: nothing about what was read, where, or what was expected. Invalid input: the same, only that the input was at fault. The third, position 4, found L, which is no element, did you "
            "mean NaCl: it tells all three.")
def three(c):
    page(c, FULL, 2.3)
    for x, words in zip((8.95, 10.65, 12.45), ("what", "where", "expected"), strict=True):
        c.text((x, 5.45), STRUT + words, color=RAW)
    rows = ((4.4, ["error"], (0, 0, 0)), (3.05, ["invalid input"], (0, 0, 0)),
            (1.1, ['position 4: found "L",', "which is no element;", 'did you mean "NaCl"?'], (1, 1, 1)))
    for y, words, marks in rows:
        h = 0.3 + 0.28 * len(words)
        good = all(marks)
        card(c, 0.1, y - h, 7.9, y + h, color=GOOD if good else "muted", fill=PAPER, r=0.08, width=1.3 if good else 0.8)
        for k, w in enumerate(words):
            row(c, 0.45, y + 0.26 * (len(words) - 1) - 0.52 * k, w)
        for x, m in zip((8.95, 10.65, 12.45), marks, strict=True):
            (tick if m else cross)(c, x, y)


@figure("f5-01-finger-at-the-fault", size=(FULL, 1.6), kind="drawing",
        alt="The input NaCL in four boxes, with the places 1 to 4 under them. The fourth box, a capital L, is marked with an arrow. Beside it: the places 1 to 3 were read as Na and C, and at place 4 the symbol C had just ended and L, which is no element, began.")
def finger(c):
    page(c, FULL, 1.6)
    mids = strip(c, 0.4, 1.9, "NaCL", w=1.0, h=1.0, fills={0: tint(GOOD, 0.8), 1: tint(GOOD, 0.8), 2: tint(GOOD, 0.8), 3: tint(BAD, 0.75)}, places=True)
    c.arrow((mids[3][0], 0.6), (mids[3][0], 1.35), color=BAD, width=2.0)
    c.text((mids[3][0] + 0.25, 0.7), STRUT + "here", pos="right", gap=0, color=BAD)
    lines(c, 5.4, 3.3, ["Places 1 to 3 were read: Na, then C.", "Carbon is an element, so all was well."], color=GOOD)
    lines(c, 5.4, 1.95, ["Place 4 begins a new symbol, L.", "No element has it. The program stops."], color=BAD)


@figure("f5-01-ask-back", size=(FULL, 2.2), kind="drawing",
        alt="Three ways to treat the input NaCL. First, guess in silence: it prints 58.44, and nobody learns that the input was wrong. Second, stop in silence: it prints nothing. Third, say where: position 4, found L; the person mends it.")
def ask(c):
    page(c, FULL, 2.2)
    for k, (name, out, words, good) in enumerate((("guess", ["58.44 g/mol"], ["It looks right.", "Nobody learns that the", "input was mended."], False),
                                                  ("say nothing", ["(nothing)"], ["Was it the file, the", "program or the salt?", "Nobody knows."], False),
                                                  ("say where", ['position 4:', 'found "L"'], ["The person looks at one", "place, and mends the", "label too."], True))):
        x0 = 0.05 + 4.52 * k
        colour = GOOD if good else BAD
        card(c, x0, 0.1, x0 + 4.3, 5.45, color=colour, width=1.2)
        (tick if good else cross)(c, x0 + 0.45, 4.95)
        c.text((x0 + 0.85, 4.95), STRUT + name, pos="right", gap=0, color=colour)
        card(c, x0 + 0.3, 2.65, x0 + 4.0, 4.4, fill=PAPER, r=0.05)
        for i, w in enumerate(out):
            row(c, x0 + 0.6, 3.52 + 0.27 * (len(out) - 1) - 0.54 * i, w, color="ink" if out != ["(nothing)"] else RAW)
        lines(c, x0 + 0.3, 2.0, words, step=0.56)


@figure("f5-01-check-message", size=(FULL, 2.0), kind="drawing",
        alt="Check question. Four answers of a program to the input MgCL2. A: error 22. B: position 4 is wrong. C: position 4, found L, which is no element, did you mean MgCl2. D: MgCl2 95.205 g/mol.")
def check(c):
    page(c, FULL, 2.0)
    row(c, 0.7, 4.65, "input: MgCL2")
    for k, words in enumerate(("error 22", "position 4 is wrong", 'position 4: found "L", which is no element; did you mean "MgCl2"?', "MgCl2 95.205 g/mol")):
        y = 3.75 - 1.02 * k
        c.text((0.3, y), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        card(c, 0.6, y - 0.4, 13.4, y + 0.4, fill=PAPER, r=0.05)
        row(c, 0.75, y, words)
    assert f"{mass({'Mg': 1, 'Cl': 2}):.3f}" == "95.205"


@figure("f5-01-error-program-sees", size=(FULL, 2.25), kind="drawing",
        alt="A wrong idea and the fact. The idea: the program knows that OH is a group, and so it doubles both atoms. The fact: it follows six rules, and it reads He(LiNe)2 without a word and prints 58.243 gram per mole, although no "
            "such substance exists.")
def sees(c):
    page(c, FULL, 2.25)
    card(c, 0.05, 0.1, 5.9, 5.55, color=BAD, width=1.2)
    card(c, 6.2, 0.1, 13.41, 5.55, color=GOOD, width=1.2)
    cross(c, 0.5, 5.05)
    c.text((0.9, 5.05), STRUT + "the idea", pos="right", gap=0, color=BAD)
    lines(c, 0.45, 4.1, ["The program knows that OH", "is a group. It knows what a", "calcium ion needs, and it", "will notice nonsense."], step=0.56)
    c.label((2.95, 1.1), r"\mathrm{Ca(OH)_2}", pos="center", size="large")
    tick(c, 6.65, 5.05)
    c.text((7.05, 5.05), STRUT + "the fact", pos="right", gap=0, color=GOOD)
    strip(c, 6.75, 3.55, "He(LiNe)2", w=0.68, h=0.8)
    row(c, 6.75, 2.95, "He(LiNe)2 58.243 g/mol")
    assert f"{mass({'He': 1, 'Li': 2, 'Ne': 2}):.3f}" == "58.243", mass({"He": 1, "Li": 2, "Ne": 2})
    lines(c, 6.65, 2.2, ["Six rules, and nothing else. No such", "substance exists. The program reads", "it, weighs it and says nothing."], step=0.56)
