"""F5, Chapter 1: the pictures of the problems, of a solution, and of the summary."""

from _f5_01 import BAD, CHOSEN, FINE, GOOD, LOST, RAW, STRUT, card, code, cut, lines, mass, page, pile, row, steps, strip, tint

from chb.figlib import FULL, figure

COUNT = ['text := "C6H12O6"', "n := 0", "for _, r := range text {", "    if r >= 'A' && r <= 'Z' {", "        n = n + 1", "    }", "}", "fmt.Println(n)"]


@figure("f5-01-problem-read-loop", size=(0.85 * FULL, 1.85), kind="drawing",
        alt="Eight lines of a program. The text is C6H12O6, and n is 0. For each character r of the text: if r lies between capital A and capital Z, n becomes n plus 1. At the end n is printed.")
def read_loop(c):
    page(c, 0.85 * FULL, 1.85)
    code(c, 0.1, 4.6, COUNT, 6.6, step=0.53)
    lines(c, 7.1, 3.4, ["Input:"], color=RAW)
    row(c, 7.1, 2.85, "C6H12O6")
    lines(c, 7.1, 1.95, ["What comes out?"], color=CHOSEN)


@figure("f5-01-problem-square-brackets", size=(0.9 * FULL, 1.9), kind="drawing",
        alt="The formula [Co(NH3)6]Cl3 in a strip. The square brackets are marked in one colour, the round ones in another. Below, a box for the complex holds Co and a box NH3 with the words six times, and beside it stands Cl with three times.")
def square(c):
    w = 0.9 * FULL
    page(c, w, 1.9)
    text = "[Co(NH3)6]Cl3"
    fills = {k: tint(CHOSEN if r in "[]" else LOST, 0.75) for k, r in enumerate(text) if r in "[]()"}
    strip(c, (2.54 * w - 13 * 0.85) / 2, 3.55, text, w=0.85, h=0.85, fills=fills)
    card(c, 1.2, 0.45, 7.9, 2.9, color=CHOSEN, fill=tint(CHOSEN, 0.93), width=1.4)
    c.label((2.3, 1.65), r"\mathrm{Co}", pos="center", size="large")
    card(c, 3.4, 0.95, 5.4, 2.35, color=LOST, fill="white", width=1.3)
    c.label((4.4, 1.65), r"\mathrm{NH_3}", pos="center", size="large")
    c.text((5.6, 1.65), STRUT + "six times", pos="right", gap=0, color=LOST)
    c.label((9.0, 1.65), r"\mathrm{Cl}", pos="center", size="large")
    c.text((9.5, 1.65), STRUT + "three times", pos="right", gap=0)


@figure("f5-01-answer-pile", size=(FULL, 2.55), kind="drawing",
        alt="The pile for (NH4)2SO4 in six pictures. Opening bracket: two empty lists. N: nitrogen 1 on top. H4: hydrogen 4 on top. Closing bracket with 2: one list with nitrogen 2 and hydrogen 8. S: sulfur 1 more. O4: oxygen 4 more.")
def answer(c):
    page(c, FULL, 2.55)
    got = steps("(NH4)2SO4")
    assert len(got) == 7 and got[-1][1] == [{"N": 2, "H": 8, "S": 1, "O": 4}] and f"{mass(got[-1][1][0]):.3f}" == "132.134"
    for k, (read, lists) in enumerate(got[1:]):
        x, y = 2.25 + 4.5 * (k % 3), 4.1 - 3.25 * (k // 3)
        c.text((x, y - 0.35), STRUT + rf"{k + 1}. read \texttt{{{read}}}", size=FINE)
        pile(c, x, y, lists, width=3.9)


@figure("f5-01-summary-hello", size=(FULL, 2.45), kind="drawing",
        alt="The chapter in one picture. Seven characters of Ca(OH)2, cut into six pieces, become with the pile one list: calcium 1, oxygen 2, hydrogen 2. The masses make 74.092 gram per mole out of it. A second way leads down from the characters: when one of them does not fit, a message "
            "says the place, what was found and what was expected.")
def summary(c):
    page(c, FULL, 2.45)
    strip(c, 0.1, 4.75, "Ca(OH)2", w=0.62, h=0.72)
    c.text((2.27, 5.8), STRUT + "seven characters")
    x = 7.0
    for p in cut("Ca(OH)2"):
        strip(c, x, 4.75, p, w=0.62, h=0.72, fills={0: tint(CHOSEN, 0.85), 1: tint(CHOSEN, 0.85)})
        x += 0.62 * len(p) + 0.28
    assert len(cut("Ca(OH)2")) == 6
    c.text((9.85, 5.8), STRUT + "six pieces")
    c.arrow((4.65, 5.1), (6.75, 5.1), color=CHOSEN, width=1.6)
    c.text((5.7, 5.4), STRUT + "cut", color=CHOSEN)
    c.arrow((9.85, 4.5), (9.85, 3.75), color=CHOSEN, width=1.6)
    c.text((10.1, 4.15), STRUT + "pile", pos="right", gap=0, color=CHOSEN)
    atoms = steps("Ca(OH)2")[-1][1][0]
    pile(c, 9.85, 2.6, [atoms], width=4.6)
    c.text((9.85, 2.2), STRUT + "one list")
    c.arrow((9.85, 1.85), (9.85, 1.15), color=CHOSEN, width=1.6)
    c.text((10.1, 1.5), STRUT + "add the masses", pos="right", gap=0, color=CHOSEN)
    c.label((9.85, 0.7), rf"{mass(atoms):.3f}\ \mathrm{{g/mol}}", pos="center", color=GOOD, size="large")
    c.arrow((2.27, 4.5), (2.27, 3.3), color=BAD, width=1.6)
    c.text((2.5, 3.9), STRUT + "one does not fit", pos="right", gap=0, color=BAD)
    card(c, 0.1, 0.9, 5.9, 3.15, color=BAD, r=0.08)
    lines(c, 0.4, 2.6, ["A message has three parts:", "the place, what was found,", "and what was expected.", "No number is printed after it."], step=0.45)
