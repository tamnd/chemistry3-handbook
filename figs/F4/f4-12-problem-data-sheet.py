"""F4, Chapter 12, fig:smi-problem-sheet. A part of the data sheet of a window cleaner that does not exist, with two wrong CAS numbers."""

from _f4_12 import COUNT, mono, page, tint

from chb.figlib import FULL, figure

ROWS = (("water", "7732-18-5", "the liquid"), ("ethanol", "67-63-0", "dries without marks"), ("citric acid", "77-29-9", "takes lime away"))


def passes(number):
    ds = [int(x) for x in number.replace("-", "")][::-1]
    return sum(n * d for n, d in enumerate(ds[1:], 1)) % 10 == ds[0]


assert [passes(n) for _, n, _ in ROWS] == [True, True, False]


@figure("f4-12-problem-data-sheet", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="A part of a sheet of paper with the title Clear Pane, window cleaner, part 3: what is in it. A table with three rows: water, 7732-18-5, the liquid; ethanol, 67-63-0, dries "
            "without marks; citric acid, 77-29-9, takes lime away.")
def sheet(c):
    page(c, FULL, 1.85)
    c.path([(1.4, 0.15), (12.1, 0.15), (12.1, 4.55), (1.4, 4.55)], closed=True, fill="white", color="muted", width=1.0)
    c.rounded_rect(1.4, 3.65, 12.1, 4.55, 0.0, fill="light", color="muted", width=1.0)
    c.label((1.7, 4.1), r"\strut Clear Pane, window cleaner. \ Part 3: what is in it", pos="right", math=False, gap=0)
    for x, words in ((1.7, "Substance"), (5.0, "CAS number"), (8.2, "What it is for")):
        c.label((x, 3.2), rf"\strut {words}", pos="right", math=False, gap=0, color="mutedtext")
    for k, (name, number, use) in enumerate(ROWS):
        y = 2.45 - 0.8 * k
        c.segment((1.6, y + 0.4), (11.9, y + 0.4), color="light", width=0.8)
        c.rounded_rect(4.85, y - 0.3, 7.2, y + 0.3, 0.06, fill=tint(COUNT, 0.88), color=None)
        c.label((1.7, y), rf"\strut {name}", pos="right", math=False, gap=0)
        c.label((5.0, y), r"\strut " + mono(number), pos="right", math=False, gap=0)
        c.label((8.2, y), rf"\strut {use}", pos="right", math=False, gap=0)
