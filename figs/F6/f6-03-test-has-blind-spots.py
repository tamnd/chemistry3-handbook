"""F6, Chapter 3, fig:scp-blind. Eight liquids from acid to alkaline over the colours of red cabbage juice, in a drawing.
The order is that of common values of pH; the numbers stay out of the picture, because the chapter does not use pH."""

from _f6_03 import FULL, GREY, W, canvas, figure, say, tint

COLOURS = "real"
PH = (("lemon juice", 2.3), ("vinegar", 2.6), ("milk", 6.6), ("water", 7.0), ("sugar in water", 7.0), ("alcohol in water", 7.0), ("baking soda in water", 8.3), ("washing soda in water", 11.3))
assert [p for _, p in PH] == sorted(p for _, p in PH)
BAND = ("#D1315B", "#D1315B", "#9A6BB0", "#7A5AA6", "#7A5AA6", "#7A5AA6", "#3F74B8", "#2E8B6B")
GROUPS = ((0, 2, "red"), (2, 6, "violet"), (6, 7, "blue"), (7, 8, "green"))


@figure("f6-03-test-has-blind-spots", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Eight liquids in a row from acid to alkaline, with a colour under each. Lemon juice and vinegar: red. Milk, water, sugar in water and alcohol in water: violet. Baking soda in water: blue. Washing soda in water: green.")
def row(c):
    canvas(c, FULL, 1.95)
    step = (W - 0.2) / 8
    for k, ((name, _), colour) in enumerate(zip(PH, BAND, strict=True)):
        x = 0.1 + step * (k + 0.5)
        words = name.replace(" in water", "").split(" ") if name != "water" else ["water"]
        words = [*words, "in water"] if name.endswith("in water") else words
        for i, line in enumerate(words):
            say(c, x, 2.62 + 0.42 * (len(words) - 1 - i), line)
        c.polygon([(x - step / 2, 1.35), (x + step / 2, 1.35), (x + step / 2, 2.2), (x - step / 2, 2.2)], color=None, fill=tint(colour, 0.15))
    for a, b, words in GROUPS:
        x0, x1 = 0.1 + step * a + 0.1, 0.1 + step * b - 0.1
        c.path([(x0, 1.2), (x0, 1.05), (x1, 1.05), (x1, 1.2)], color=GREY, width=0.9)
        say(c, (x0 + x1) / 2, 0.68, words)
    say(c, W / 2, 0.2, "The test cannot tell apart the liquids under one bracket.", color=GREY)
    c.path([(3.0, 4.6), (0.2, 4.6)], color=GREY, width=1.1, arrow="->")
    c.path([(W - 3.0, 4.6), (W - 0.2, 4.6)], color=GREY, width=1.1, arrow="->")
    say(c, 3.2, 4.6, "more acid", pos="right", color=GREY)
    say(c, W - 3.2, 4.6, "more alkaline", pos="left", color=GREY)
