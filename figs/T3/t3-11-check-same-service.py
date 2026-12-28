"""T3, Chapter 11, fig:fpr-check-service. The check question: four pairs and their two numbers."""

from _t3 import GREY, page, says, words
from _t3_11 import table

from chb.figlib import figure

ROWS = (("", "one thing", "the other thing"),
        ("A", "1 L of wall paint: 2.4 kg", "1 L of another wall paint: 2.1 kg"),
        ("B", "1000 h of light, 800 lm: 1.6 kg", "1000 h of light, 800 lm: 9.0 kg"),
        ("C", "a bicycle for ten years: 120 kg", "a bus ticket: 0.8 kg"),
        ("D", "a warm coat: 18 kg", "a rain jacket: 12 kg"))


@figure("t3-11-check-same-service", size=(5.3, 2.4), kind="drawing",
        alt="A table with four pairs. A: one litre of wall paint, 2.4 kilograms, and one litre of another wall paint, 2.1 kilograms. B: 1000 hours of light of 800 lumens, 1.6 kilograms, and the same light with 9.0 kilograms. C: a bicycle for ten years, 120 kilograms, and a bus ticket, 0.8 kilograms. D: a warm coat, 18 kilograms, and a rain jacket, 12 kilograms.")
def fig(c):
    page(c, 5.3, 2.4)
    c.rounded_rect(0.2, 1.0, 13.25, 5.9, 0.15, color=GREY, width=0.8)
    table(c, 0.45, 5.4, (0.7, 5.9, 5.9), ROWS, step=0.9)
    says(c, 13.2, 0.45, "invented numbers, in kg CO$_2$e")
