"""F4, Chapter 2, fig:sym-berzelius. Letters of the paper of 1814 beside those of today, and a formula with its number above."""

from _f4_signs import MARK, MINUS, NAME, STRUT, page, tint

from chb.figlib import FULL, figure

ROWS = (("sulfur", "S", "S"), ("iron", "Fe", "Fe"), ("copper", "Cu", "Cu"), ("magnesium", "Ms", "Mg"), ("chromium", "Ch", "Cr"),
        ("sodium", "So", "Na"), ("potassium", "Po", "K"))
assert all(NAME[new] == name for name, _, new in ROWS)


@figure("f4-02-letters-berzelius", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="A table with seven elements, the letters of 1814 and those of today. Sulfur S, iron Fe and copper Cu are the same. "
            "Magnesium was Ms and is Mg, chromium was Ch and is Cr, sodium was So and is Na, potassium was Po and is K. Below, "
            "sulfate of copper in 1814: Cu O plus S O with a small 3 above the second O. Today CuSO4.")
def letters_berzelius(c):
    page(c, FULL, 1.9)
    x0, w = 1.75, 1.66
    for y, words in ((4.05, "1814"), (3.3, "today")):
        c.text((0.15, y), STRUT + words, pos="right", gap=0, color="mutedtext")
    for k, (name, old, new) in enumerate(ROWS):
        x = x0 + w * (k + 0.5)
        if old != new:
            c.polygon([(x - 0.8, 2.95), (x + 0.8, 2.95), (x + 0.8, 4.4), (x - 0.8, 4.4)], fill=tint(MINUS, 0.9), color=None)
        c.text((x, 4.65), STRUT + name)
        c.label((x, 4.05), rf"\mathrm{{{old}}}", pos="center", color=MINUS if old != new else "ink")
        c.label((x, 3.3), rf"\mathrm{{{new}}}", pos="center", color=MARK)
    c.segment((0.1, 2.6), (13.36, 2.6), color="light", width=0.8)
    c.text((0.15, 1.95), STRUT + "one salt", pos="right", gap=0, color="mutedtext")
    c.text((4.6, 1.95), STRUT + "1814", color="mutedtext")
    c.text((10.2, 1.95), STRUT + "today", color="mutedtext")
    c.label((4.6, 1.0), r"\mathrm{Cu\,O + S\,\overset{3}{O}}", pos="center", size="Large", color=MINUS, box=(3.4, 0.8))
    c.label((10.2, 0.95), r"\mathrm{CuSO_4}", pos="center", size="Large", color=MARK)
