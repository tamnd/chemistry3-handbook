"""A3, Chapter 5, fig:glw-summary. A colour and a glow side by side, box by box."""

from _a3_05 import FULL, GLOW, page, rect, words

from chb.figlib import figure


@figure("a3-05-summary-colour-or-glow", size=(FULL, 3.6), kind="drawing",
        alt="A table with two columns, a colour and a glow, and five rows. The question: how much is missing, or how much is "
            "there. The zero: a blank with 100 percent, or a blank that is dark. The detector: behind the cell, or at a right "
            "angle. The choice: one wavelength, or two. The line bends: because of stray light, or because the first layers "
            "take the light.")
def fig(c):
    page(c, FULL, 3.6)
    rows = (
        ("the question", "how much is missing?", "how much is there?"),
        ("the blank", "gives the 100 \\%", "gives the zero"),
        ("the detector", "behind the cell", "at a right angle"),
        ("the choice", "one wavelength", "two wavelengths"),
        ("a strong cup", "lets no light through", "keeps its middle dark"),
    )
    rect(c, 3.0, 7.6, 8.0, 8.5, color="ink", fill="#94A3B8", k=0.7)
    rect(c, 8.2, 7.6, 13.2, 8.5, color=GLOW, fill=GLOW, k=0.8)
    words(c, 5.5, 8.05, "a colour")
    words(c, 10.7, 8.05, "a glow", color=GLOW)
    for i, (name, a, b) in enumerate(rows):
        y = 6.75 - 1.45 * i
        words(c, 0.2, y, name, pos="right", color="mutedtext")
        rect(c, 3.0, y - 0.62, 8.0, y + 0.62, color="ink", width=0.7)
        rect(c, 8.2, y - 0.62, 13.2, y + 0.62, color=GLOW, width=0.7)
        words(c, 5.5, y, a)
        words(c, 10.7, y, b)
