"""F6, Chapter 3, fig:scp-clever. What each of the four elements explains, and what it has to leave open."""

from _f6_03 import EARTH, FIRE, FULL, GREY, TODAY, W, WATER, canvas, figure, say, tint

ROWS = (("earth", EARTH, "why a stone is hard and falls", "why iron is heavier than stone"),
        ("water", WATER, "why ice melts and mud dries", "why oil flows and does not mix with it"),
        ("air", TODAY, "why bubbles and steam go up", "why some kinds of air put out a flame"),
        ("fire", FIRE, "why a flame rises and warms", "why it goes out under a closed lid"))


@figure("f6-03-why-it-was-clever", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table with four rows. Earth explains why a stone is hard and falls, and leaves open why iron is heavier than stone. Water explains why ice melts and mud dries, and leaves open why oil flows and does not mix with it. "
            "Air explains why bubbles and steam go up, and leaves open why some kinds of air put out a flame. Fire explains why a flame rises and warms, and leaves open why it goes out under a closed lid.")
def table(c):
    canvas(c, FULL, 1.95)
    say(c, 2.0, 4.55, r"\textbf{explains well}", pos="right")
    say(c, 7.2, 4.55, r"\textbf{has to leave open}", pos="right")
    for k, (name, colour, well, left) in enumerate(ROWS):
        y = 3.75 - 1.02 * k
        c.rounded_rect(0.1, y - 0.42, 1.75, y + 0.42, 0.1, color=colour, fill=tint(colour, 0.8), width=1.0)
        say(c, 0.92, y, r"\textbf{" + name + "}")
        say(c, 2.0, y, well, pos="right")
        say(c, 7.2, y, left, pos="right")
        if k:
            c.segment((1.95, y + 0.51), (W - 0.1, y + 0.51), color=GREY, width=0.4)
