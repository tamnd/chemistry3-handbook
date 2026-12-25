"""F6, Chapter 8, fig:smo-look-first. The place on the shelf where nothing stands."""

from _f6_08 import GREY, SLIP, WIDE, arrow, board, bottle, canvas, ch, figure, say


@figure("f6-08-look-here-first", size=(WIDE, 1.95), aspect="auto", kind="drawing",
        alt="A part of the shelf. At the left stands a bottle CH2Cl2 and at the right a bottle CHCl3. Between them is a dashed outline of a bottle with the label CH2Cl2, second kind, and an arrow points to it: here stands nothing.")
def gap(c):
    canvas(c, WIDE, 1.95)
    board(c, 0.05, 6.9, 0.55, 0.28)
    bottle(c, 1.15, 0.57, ch("CH2Cl2"), w=1.75, h=3.3)
    bottle(c, 3.45, 0.57, [ch("CH2Cl2"), "second kind"], w=1.95, h=3.3, there=False)
    bottle(c, 5.75, 0.57, ch("CHCl3"), w=1.75, h=3.3, level=0.45)
    say(c, 3.45, 4.68, "Here stands nothing.", color=SLIP)
    arrow(c, (3.45, 4.42), (3.45, 3.78), SLIP)
    say(c, 7.15, 3.2, ["The label is written,", "because one shape", "asks for this bottle.", "Did nobody look, or", "is the shape wrong?"], pos="right", color=GREY)
