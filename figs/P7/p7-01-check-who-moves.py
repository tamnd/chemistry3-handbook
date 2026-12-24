"""P7, Chapter 1, fig:mob-check-who-moves. Four sentences about one loop."""

from _p7 import STRUT, page, tint
from _p7_01 import cell

from chb.figlib import figure

COLOURS = "real"
WORDS = {
    "A": ("Electrons go through the", "wire and through the liquid."),
    "B": ("In the liquid plus goes to the", "copper, minus to the zinc,", "and both count."),
    "C": ("The current is smaller in", "the liquid, because ions", "are slow."),
    "D": ("In the wire the electrons", "go to the zinc."),
}


@figure("p7-01-check-who-moves", size=(4.8, 2.9), kind="drawing",
        alt="A box of liquid with a zinc strip and a copper strip joined by a wire, and four sentences. A: electrons go "
            "through the wire and through the liquid. B: in the liquid plus goes to the copper, minus to the zinc, and both "
            "count. C: the current is smaller in the liquid, because ions are slow. D: in the wire the electrons go to the zinc.")
def who(c):
    page(c, 4.8, 2.9)
    p, q = cell(c, 4.2, 3.75, 8.0, 5.5, 5.1)
    c.path([p, (p[0], 6.6), (q[0], 6.6), q], width=1.0)
    c.text((p[0] - 0.2, 6.1), STRUT + "zinc", pos="left", gap=0)
    c.text((q[0] + 0.2, 6.1), STRUT + "copper", pos="right", gap=0)
    for k, (letter, lines) in enumerate(WORDS.items()):
        x, y = (0.1 + 6.1 * (k % 2), 1.85 - 1.7 * (k // 2))
        c.rounded_rect(x, y, x + 5.85, y + 1.55, 0.12, color="muted", width=0.7, fill=tint("#6B7280", 0.94))
        c.text((x + 0.35, y + 0.775), r"\textbf{" + letter + "}")
        for j, w in enumerate(lines):
            c.text((x + 0.65, y + 0.775 + 0.23 * (len(lines) - 1) - 0.46 * j), STRUT + w, pos="right", gap=0)
