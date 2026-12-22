"""F2, Chapter 2, fig:lbl-strength-of-vinegar. Acetic acid in water at four strengths, and what the list asks for on the label."""

from _f2_label import card, left, pictures

from chb.figlib import FULL, figure

COLOURS = "real"

# Entry 607-002-00-6 of Annex VI: H315 and H319 from 10 to below 25 %, H314 from 25 %; H226 for the acid itself
CARDS = [(r"5 \%", [], "", ["no class", "from the acid"]), (r"15 \%", ["GHS07"], "Warning", ["skin irritation,", "serious eye", "irritation"]),
         (r"30 \%", ["GHS05"], "Danger", ["severe skin", "burns and", "eye damage"]),
         ("undiluted", ["GHS02", "GHS05"], "Danger", ["flammable; severe", "skin burns and", "eye damage"])]


@figure("f2-02-strength-of-vinegar", size=(FULL, 2.1), kind="drawing",
        alt="Four labels for acetic acid in water. 5 %: no picture, no word. 15 %: exclamation mark, Warning, irritates skin and eyes. 30 %: "
            "corrosion, Danger, severe skin burns and eye damage. Undiluted: flame and corrosion, Danger, flammable, severe skin burns and eye damage.")
def strength(c):
    c.view(0, 13.4, 0, 5.3)
    for i, (name, codes, word, lines) in enumerate(CARDS):
        x = 0.05 + 3.36 * i
        card(c, x, 0.05, x + 3.2, 5.25)
        c.text((x + 1.6, 4.8), name, size="large", gap=0)
        r = 0.76
        pictures(c, x + 1.6 - r * len(codes), 3.45, r, codes, gap=0)
        if word:
            c.text((x + 1.6, 2.2), word, size="large", gap=0)
        for j, line in enumerate(lines):
            c.text((x + 1.6, 1.5 - 0.42 * j), line, gap=0)
