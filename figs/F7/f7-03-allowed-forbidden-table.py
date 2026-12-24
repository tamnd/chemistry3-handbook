"""F7, Chapter 3, fig:fbd-table. What the two answers mean."""

from _f7_03 import RIGHT, WRONG, page

from chb.figlib import FULL, figure

HEAD = ("", "forbidden", "allowed")
ROWS = [("it says", ("zero, for each thing", "with this list of moves"), ("the list does not", "make it zero")),
        ("it leaves open", ("nothing", ""), ("large, small, or", "zero by accident")),
        ("an example", ("the arrow of the flat", "molecule boron trifluoride"), ("the arrow of carbon", "monoxide: 0.112 D")),
        ("you prove it wrong", ("one sure value that is", "not zero: then the list", "is not what you thought"), ("no measured value can,", "not even zero")),
        ("still ask", ("is the shape right?", "is it at rest and perfect?"), ("how large is it?",))]


@figure("f7-03-allowed-forbidden-table", size=(FULL, 3.4), kind="drawing",
        alt="A table with two columns. Forbidden: it says that the value is zero for each thing with this list of moves; it leaves nothing open; an example is the arrow of BF3; one sure value that is not zero shows that the list is not what you thought; still ask if the shape is right, at rest and perfect. Allowed: the list does not make it zero; it can be large, small, or zero by accident; an example is CO with 0.112 debye; no measured value can prove it wrong, not even zero; still ask how large it is.")
def table(c):
    page(c, FULL, 3.4)
    x = (0.25, 3.75, 8.7)
    for words, at, color in zip(HEAD, x, ("ink", WRONG, RIGHT), strict=True):
        if words:
            c.text((at, 8.2), words, pos="right", gap=0, color=color)
    y = 7.85
    c.segment((0.2, y), (13.2, y), color="ink", width=1.0)
    for name, *cells in ROWS:
        lines = max(len(q) for q in cells)
        h = 0.5 * lines + 0.38
        c.text((x[0], y - 0.42), name, pos="right", gap=0, color="muted", size="small")
        for at, words in zip(x[1:], cells, strict=True):
            for k, line in enumerate(words):
                if line:
                    c.text((at, y - 0.42 - 0.5 * k), line, pos="right", gap=0, size="small")
        y -= h
        c.segment((0.2, y), (13.2, y), color="light", width=0.8)
    assert y > 0.1, y
