"""F6, Chapter 3, fig:scp-red-green. A drop of syrup of violets on white paper: with an acid, by itself, with an alkali (Boyle 1664, Experiment XX)."""

from _f6_03 import FULL, GREY, RED, W, arrow, canvas, figure, math, say, tint

COLOURS = "real"
BLUE, GREEN = "#4A55B5", "#2E8B57"
DROPS = ((2.6, RED, "red", "with an acid"), (W / 2, BLUE, "blue", "by itself"), (W - 2.6, GREEN, "green", "with an alkali"))


@figure("f6-03-violets-red-green", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Three drops on white paper. In the middle the syrup of violets by itself: blue. An arrow to the left, with an acid: red. An arrow to the right, with an alkali: green.")
def drops(c):
    canvas(c, FULL, 1.6)
    for x, colour, name, words in DROPS:
        c.polygon([(x - 1.65, 1.2), (x + 1.5, 1.2), (x + 1.65, 3.75), (x - 1.5, 3.75)], color=GREY, fill="white", width=0.8)
        c.polygon([(x + (0.85 + 0.02 * math.sin(3 * t)) * math.cos(t), 2.48 + 0.72 * math.sin(t)) for t in (2 * math.pi * i / 60 for i in range(60))],
                  color=colour, fill=tint(colour, 0.25), width=1.2)
        c.polygon([(x - 0.35 + 0.2 * math.cos(t), 2.8 + 0.1 * math.sin(t)) for t in (2 * math.pi * i / 30 for i in range(30))], color=None, fill=tint(colour, 0.75))
        say(c, x, 0.75, r"\textbf{" + name + "}")
        say(c, x, 0.3, words, color=GREY)
    arrow(c, (W / 2 - 1.75, 2.5), (4.4, 2.5))
    arrow(c, (W / 2 + 1.75, 2.5), (W - 4.4, 2.5))
