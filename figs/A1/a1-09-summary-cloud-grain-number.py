"""A1, Chapter 9, fig:grv-summary. Five steps from the cloud to the number, and below each what can go wrong."""

from _a1_09 import PRODUCT, STRUT, W, WRONG, balance, box, floor_layer, glass, go, heap, lines, page, salt, snow, tint

from chb.figlib import FULL, figure

H = 2.75
STEPS = (("cloud", ("some of the ion", "stays in the water")), ("grain", ("too small: it runs", "through the filter")), ("clean grain", ("a guest is still", "in the crystal")),
         ("mass", ("some water has", "not left yet")), ("number", ("the formula is", "not the right one")))


@figure("a1-09-summary-cloud-grain-number", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five boxes with arrows between them: cloud, grain, clean grain, mass, number. Below them stands what can go wrong: some of the ion stays in the water; too small, it runs through the filter; a guest is still in the crystal; some "
            "water has not left yet; the formula is not the right one.")
def steps(c):
    page(c, FULL, H)
    s = W / 5
    c.text((0.1, 1.95), STRUT + "what can go wrong", pos="right", color=WRONG)
    for i, (t, bad) in enumerate(STEPS):
        x = (i + 0.5) * s
        box(c, x - 1.12, 2.55, x + 1.12, 5.7, fill=tint(PRODUCT, 0.94), color=PRODUCT, width=1.1)
        c.text((x, 6.2), STRUT + f"\\textbf{{{t}}}")
        if i:
            go(c, (i * s - 0.2, 4.1), (i * s + 0.2, 4.1))
        lines(c, x, 0.95, bad, color="mutedtext")
        if i == 0:
            glass(c, x, 2.95, 1.5, 2.2, 0.85)
            snow(c, x - 0.7, 3.0, x + 0.7, 4.75, 45, 0.05, 2)
        elif i == 1:
            glass(c, x, 2.95, 1.5, 2.2, 0.85)
            floor_layer(c, x, 2.97, 1.45, 0.5, 4)
        elif i == 2:
            salt(c, x - 0.63, 3.5, 5, 5, 0.31)
        elif i == 3:
            top = balance(c, x, 2.85, "0.2487 g", 2.0)
            heap(c, x, top, 1.0, 0.45)
        else:
            lines(c, x, 4.1, ("$m \\times F$", "$=$", "$102.4\\,$mg"), step=0.6)
