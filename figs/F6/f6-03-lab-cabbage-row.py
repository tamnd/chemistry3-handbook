"""F6, Chapter 3, fig:scp-lab-row. The tray of the lab: five cups with juice of red cabbage, and the secret one."""

from _f6_03 import FULL, GREY, W, canvas, figure, glass, say, tint

COLOURS = "real"
CUPS = (("vinegar", "#D1315B"), ("lemon juice", "#D1315B"), ("water", "#6D5BB0"), ("soda", "#3E86A8"), ("milk", "#C9B8DA"))


@figure("f6-03-lab-cabbage-row", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="A tray with white paper and six plastic cups. Vinegar and lemon juice: red. Water: violet blue. Soda: blue green. Milk: pale lilac. The sixth cup is grey with a question mark, and a folded slip of paper lies beside it.")
def tray(c):
    canvas(c, FULL, 1.7)
    c.polygon([(0.1, 0.85), (W - 0.1, 0.85), (W - 0.4, 1.35), (0.4, 1.35)], color=GREY, fill=tint(GREY, 0.75), width=1.0)
    c.polygon([(0.6, 0.95), (W - 0.6, 0.95), (W - 0.8, 1.27), (0.8, 1.27)], color=GREY, fill="white", width=0.6)
    for k, (name, colour) in enumerate((*CUPS, ("the sixth", GREY))):
        x = 1.55 + 1.95 * k
        glass(c, x, 1.15, 1.2, 2.2, 1.05, colour, 0.25 if k != 5 else 0.7)
        say(c, x, 0.42, name)
        if k == 5:
            say(c, x, 1.68, "?", size="Large")
            c.polygon([(x + 0.85, 1.05), (x + 1.45, 1.05), (x + 1.4, 1.4), (x + 0.9, 1.4)], color=GREY, fill="#FBF3DF", width=0.8)
            c.segment((x + 0.87, 1.22), (x + 1.43, 1.22), color=GREY, width=0.6)
    say(c, 5.45, 3.9, "five cups that you know", color=GREY)
    say(c, 11.3, 3.9, "one that you do not", color=GREY)
