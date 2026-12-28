"""T3, Chapter 5, fig:cbr-wrong-only-faster. One vapour over copper and over an oxide."""

from _t3 import GREY, MASS, STRUT, arrow, box, page, tint, words

from chb.figlib import figure


@figure("t3-05-error-only-faster", size=(5.3, 2.4), kind="drawing",
     alt="From one box with the vapour C5H12O two tubes with grains lead away. The upper tube holds copper, and C5H10O and hydrogen come out. The lower tube holds an oxide of thorium, and C5H10 and water come out.")
def twotubes(c):
    page(c, 5.3, 2.4)
    a = box(c, 1.9, 3.0, 2.8, 1.5, ["one vapour", "C₅H₁₂O"], MASS, line=0.55)
    for y, t, out, col in ((4.55, "copper", "C₅H₁₀O and H₂", "#A65329"), (1.45, "thorium oxide", "C₅H₁₀ and H₂O", GREY)):
        c.polygon([(5.0, y - 0.5), (8.8, y - 0.5), (8.8, y + 0.5), (5.0, y + 0.5)], fill=None, color="ink", width=1.3)
        for j in range(3):
            for i in range(12 - j % 2):
                c.circle((5.26 + 0.3 * i + 0.15 * (j % 2), y - 0.29 + 0.29 * j), 0.13, fill=tint(col, 0.4), color=col, width=0.5)
        words(c, 6.9, y + 0.8, t, colour=col)
        arrow(c, [(3.4, 3.0 + (0.3 if y > 3 else -0.3)), (4.9, y)])
        arrow(c, [(8.9, y), (9.8, y)])
        c.text((9.95, y), STRUT + out, pos="right", gap=0)
    words(c, 6.9, 3.0, "the same heat", colour="mutedtext")
