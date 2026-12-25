"""F5, Your first hour, fig:f5-eight-messages. Eight breaks of the first program, what Go 1.26.5 said to each, and what it means.

The messages were copied from the runs. A long one is cut into two lines, and only the place in front is left out."""

from _f5_00 import BAD, CHOSEN, STRUT, W, page, tint
from _f5_01 import PITCH, row

from chb.figlib import FULL, figure

ROWS = [("the line with mass is gone", ["undefined: mass"], "I have never heard this name."),
        ("a box that nobody uses", ["declared and not used: carbon"], "You filled it. Did you forget it?"),
        ("a tool box that nobody uses", ['"math" imported and not used'], "Take the line out."),
        ("the ) of Println is gone", ["syntax error: unexpected newline in argument list;", "possibly missing comma or )"], "Something is still open."),
        ("an int times a float64", ["invalid operation: atoms * hydrogen", "(mismatched types int and float64)"], "Say that you mean it."),
        ("a second := for one name", ["no new variables on left side of :="], "The box is there. Use only =."),
        ("the curved quotation marks", ["invalid character U+201C"], "It comes from a letter program."),
        ("the wrong folder", ["go: go.mod file not found"], "Go into your folder first.")]


@figure("f5-00-eight-messages", size=(FULL, 3.3), aspect="auto", kind="map",
        alt="A table with eight rows: how the program was broken, the message, and what it means. " + " ".join(f"{k + 1}: {a}; {' '.join(m)}; {b}" for k, (a, m, b) in enumerate(ROWS)))
def eight(c):
    page(c, FULL, 3.3)
    y = 8.25
    for k, (how, message, means) in enumerate(ROWS):
        h = 0.98 if len(message) == 1 else 1.36
        if k % 2 == 0:
            c.polygon([(0.05, y - h), (W - 0.05, y - h), (W - 0.05, y), (0.05, y)], fill=tint(CHOSEN, 0.94), color=None)
        c.circle((0.42, y - 0.29), 0.2, fill=CHOSEN, color=None)
        c.text((0.42, y - 0.29), rf"\textbf{{{k + 1}}}", color="white", size="footnotesize", gap=0)
        c.text((0.8, y - 0.28), STRUT + how, pos="right", size="small", gap=0)
        c.text((6.6, y - 0.28), STRUT + r"\textit{" + means + "}", pos="right", size="small", gap=0)
        for j, line in enumerate(message):
            assert 0.8 + len(line) * PITCH < W, line
            row(c, 0.8, y - 0.7 - 0.38 * j, line, color=BAD, size="footnotesize")
        y -= h
