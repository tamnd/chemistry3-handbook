"""O3, Chapter 1: lab cards of evidence."""

from _o3_01 import GREY, MODELS, page, words

from chb.figlib import FULL, figure


@figure("o3-01-lab-cards-of-evidence", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="A sheet with three columns: the number of the card, the letters that are still in the game, and what I want to know "
            "next. The first row has the card 1, the letters A1, A2, B and C, and the question where the new O goes. Five rows are "
            "empty.")
def lab_cards_of_evidence(c):
    page(c, FULL, 2.65)
    c.rounded_rect(0.6, 0.15, 13.0, 6.6, 0.08, fill="white", color=GREY, width=0.9)
    for x, t in ((1.65, "card"), (4.9, "still in the game"), (10.0, "what I want to know next")):
        words(c, x, 6.15, t, "mutedtext")
    for k in range(7):
        c.segment((0.85, 5.8 - 0.86 * k), (12.75, 5.8 - 0.86 * k), color=GREY if k == 0 else "muted", width=0.9 if k == 0 else 0.5)
    for x in (2.7, 7.1):
        c.segment((x, 0.4), (x, 6.4), color="muted", width=0.5)
    words(c, 1.65, 5.35, "1")
    for i, t in enumerate(("A1", "A2", "B", "C")):
        words(c, 3.4 + 1.0 * i, 5.35, t, MODELS[t[0]])
    words(c, 7.4, 5.35, "Where does the new O go?", pos="right")
