"""F5, Chapter 1, Section 1: the first program, line by line, and what happens when it runs."""

from _f5_01 import CHOSEN, FINE, GOOD, PAPER, RAW, STRUT, card, code, lines, mass, page, row, tint

from chb.figlib import FULL, figure

WATER = ['name := "H2O"', "hydrogen := 1.008", "oxygen := 15.999", "mass := 2*hydrogen + oxygen", 'fmt.Println(name, mass, "g/mol")']
DIOXIDE = ['name := "CO2"', "carbon := 12.011", "oxygen := 15.999", "mass := carbon + 2*oxygen", 'fmt.Println(name, mass, "g/mol")']
assert f"{mass({'H': 2, 'O': 1}):.3f}" == "18.015" and f"{mass({'C': 1, 'O': 2}):.3f}" == "44.009"


@figure("f5-01-five-lines", size=(FULL, 1.95), kind="drawing",
        alt="The five lines of the first program with a sentence on each. Line 1: keep the text H2O under the name name. Lines 2 and 3: keep the two masses in "
            "gram per mole. Line 4: compute two times hydrogen plus oxygen and keep it. Line 5: print the three things.")
def five(c):
    page(c, FULL, 1.95)
    code(c, 0.05, 4.8, WATER, 6.55, step=0.88)
    for k, words in enumerate((["Keep a text. Its name is name."], ["Keep a number, in g/mol."], ["Keep a second number."],
                               ["Compute, and keep what", "comes out as mass."], ["Print three things in a row."])):
        y = 4.8 - 0.12 - 0.88 * (k + 0.5)
        c.segment((6.6, y), (7.1, y), color=CHOSEN, width=1.0)
        lines(c, 7.25, y + 0.23 * (len(words) - 1), words)


@figure("f5-01-from-text-to-run", size=(FULL, 1.75), kind="drawing",
        alt="Four stations in a row. A text that a person wrote, in the file main.go. The compiler, which reads the text and stops with a message when a rule of the "
            "language is broken. A program in numbers of the machine. A line that comes out: H2O 18.015 g/mol.")
def text_to_run(c):
    page(c, FULL, 1.75)
    boxes = (("your text", ["main.go"], 0.05, 2.75), ("the compiler", ["checks", "translates"], 3.55, 6.25),
             ("a program", ["numbers for", "the machine"], 7.05, 9.75), ("what comes out", [], 10.55, 13.4))
    for k, (name, words, x0, x1) in enumerate(boxes):
        card(c, x0, 1.5, x1, 3.7, color=CHOSEN if k == 1 else "muted", fill=tint(CHOSEN, 0.9) if k == 1 else "white")
        x = (x0 + x1) / 2
        c.text((x, 4.05), STRUT + name)
        for i, w in enumerate(words):
            c.text((x, 2.6 + 0.25 * (len(words) - 1) - 0.5 * i), STRUT + (rf"\texttt{{{w}}}" if k == 0 else w))
        if k < 3:
            c.arrow((x1 + 0.1, 2.6), (boxes[k + 1][2] - 0.1, 2.6), color="ink", width=1.4)
    row(c, 11.98 - 0.19 * 5, 2.9, "H2O 18.015")
    row(c, 11.98 - 0.19 * 2.5, 2.35, "g/mol")
    c.arrow((4.9, 1.4), (4.9, 0.85), color="#BE123C", width=1.4)
    c.text((4.9, 0.45), STRUT + "or a message with the number of the line", color="#BE123C")


@figure("f5-01-change-one-number", size=(FULL, 1.8), kind="drawing",
        alt="Two programs side by side. Left the one for water, which prints H2O 18.015 g/mol. Right the one for carbon dioxide. What was changed "
            "is marked: the text CO2, the name carbon, the number 12.011, and the line that adds carbon and two times oxygen. It prints CO2 44.009 g/mol.")
def change(c):
    page(c, FULL, 1.8)
    m = {(0, 9, 11): CHOSEN, (1, 0, 15): CHOSEN, (3, 8, 24): CHOSEN}
    for x, prog, marks, out in ((0.05, WATER, {}, "H2O 18.015 g/mol"), (6.86, DIOXIDE, m, "CO2 44.009 g/mol")):
        code(c, x, 4.45, prog, 6.55, step=0.52, marks=marks)
        c.arrow((x + 1.0, 1.65), (x + 1.0, 1.05), color=RAW, width=1.3)
        row(c, x + 1.4, 0.75, out, color=GOOD)
        c.text((x + 1.3, 1.35), STRUT + "prints", pos="right", gap=0, size=FINE, color=RAW)


@figure("f5-01-box-with-a-name", size=(FULL, 1.75), kind="drawing",
        alt="Three drawers with labels. The drawer oxygen holds a number with a decimal point, 15.999, of the kind float64. The drawer atoms holds a whole number, "
            "3, of the kind int. The drawer name holds a text, H2O, of the kind string.")
def drawers(c):
    page(c, FULL, 1.75)
    for x, name, kind, value, words in ((0.2, "oxygen", "float64", "15.999", "a number with a point"), (4.75, "atoms", "int", "3", "a whole number"),
                                        (9.3, "name", "string", '"H2O"', "a text")):
        card(c, x, 1.1, x + 3.95, 3.6, color="ink", fill=PAPER, width=1.1, r=0.1)
        card(c, x + 0.85, 2.75, x + 3.1, 3.3, color="muted", fill="white", width=0.7, r=0.05)
        row(c, x + 1.975 - 0.095 * len(name), 3.02, name)
        c.path([(x + 1.6, 1.42), (x + 1.7, 1.27), (x + 2.25, 1.27), (x + 2.35, 1.42)], color="ink", width=1.6)
        row(c, x + 1.975 - 0.095 * len(value), 2.1, value, color=CHOSEN)
        row(c, x + 1.975 - 0.095 * len(kind), 4.0, kind, color=RAW)
        c.text((x + 1.975, 0.6), STRUT + words)


@figure("f5-01-check-what-prints", size=(FULL, 2.6), kind="drawing",
        alt="Four short programs, A to D. A: n is 2, n becomes n plus 1, print n. B: print the text 2+2. C: a is the text 2, b is the text 2, print a "
            "plus b. D: oxygen is 15.999, oxygen becomes 16, print two times oxygen.")
def what_prints(c):
    page(c, FULL, 2.6)
    for k, prog in enumerate((["n := 2", "n = n + 1", "fmt.Println(n)"], ['text := "2+2"', "fmt.Println(text)"],
                              ['a := "2"', 'b := "2"', "fmt.Println(a + b)"], ["oxygen := 15.999", "oxygen = 16", "fmt.Println(2 * oxygen)"])):
        x, y = 0.75 + 6.9 * (k % 2), 6.3 - 3.2 * (k // 2)
        c.text((x - 0.42, y - 0.4), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        code(c, x, y, prog, 5.4, step=0.6)
