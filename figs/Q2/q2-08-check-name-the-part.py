"""Q2, Chapter 8, fig:sur-check-name-the-part. Six sentences to sort."""
from _q2_08 import FULL, card, figure, lines, page


@figure("q2-08-check-name-the-part", size=(FULL, 2.7), kind="drawing",
        alt="Six cards with a letter and a sentence. A: the wall in front of the oxygen atom turns positive. B: room has to be made between molecules that hold on to each other. C: it is almost zero for methane. D: it grows with the area of the molecule. E: it was fitted to measured values. F: the gas is pressed from 1 bar to 1 mol/L.")
def chart(c):
    page(c, FULL, 2.7)
    words = (("The wall in front of", "the oxygen atom", "turns positive"), ("Room has to be made", "between molecules that", "hold on to each other"), ("It is almost zero", "for methane"),
             ("It grows with the area", "of the molecule"), ("It was fitted to", "measured values"), ("The gas is pressed", "from 1 bar to 1 mol/L"))
    for i, w in enumerate(words):
        x, y = 0.1 + 4.48 * (i % 3), 3.6 - 3.4 * (i // 3)
        card(c, x, y, x + 4.3, y + 3.15)
        lines(c, x + 0.35, y + 2.75, "ABCDEF"[i], color="muted")
        lines(c, x + 2.15, y + 1.55 + 0.24 * (len(w) - 1), *w, step=0.48)
