"""F6, Chapter 2, fig:alc-check-sort. Eight actions and four boxes, for the check question."""

from _f6_02 import FULL, GREY, KINDS, W, card, figure, mark, page, say

ACTIONS = ("Colour cloth purple.", "Write down a dream.", "Fasten three tubes on a vessel.", "Make a medicine for a long life.",
           "Write a letter to a pupil.", "Test a metal for purity.", "Hide the art behind a riddle.", "Make copper look like gold.")


@figure("f6-02-check-sort-the-work", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Eight numbered actions: 1 colour cloth purple, 2 write down a dream, 3 fasten three tubes on a vessel, 4 make a medicine for a long life, 5 write a letter to a pupil, 6 test a metal for "
            "purity, 7 hide the art behind a riddle, 8 make copper look like gold. Below them four empty boxes: craft, medicine, hope, business.")
def sort(c):
    page(c, FULL, 2.0)
    for k, words in enumerate(ACTIONS):
        x0, y = 0.1 + (k % 2) * (W / 2), 4.7 - 0.72 * (k // 2)
        card(c, x0, y - 0.29, x0 + W / 2 - 0.2, y + 0.29)
        say(c, x0 + 0.3, y, r"\textbf{" + str(k + 1) + "}", color=GREY)
        say(c, x0 + 0.65, y, words, pos="right")
    w = W / 4
    for k, (kind, (colour, _)) in enumerate(KINDS.items()):
        x0 = 0.1 + k * w
        card(c, x0, 0.15, x0 + w - 0.2, 1.75, colour, 0.97, 1.3)
        mark(c, x0 + 0.35, 1.4, kind)
        say(c, x0 + 0.65, 1.4, kind, pos="right", color=colour)
