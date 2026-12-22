"""F1, Chapter 7, fig:req-separation. First order in five lines, with c on the left and t on the right."""

from _f1_07 import B, C

from chb.figlib import FULL, figure, tint

LINES = ((r"\dfrac{\mathrm{d}c}{\mathrm{d}t}", r"-k\,c", "the rule", "c stands on both sides"),
         (r"\dfrac{\mathrm{d}c}{c}", r"-k\,\mathrm{d}t", "separate", "divide by c, multiply by dt"),
         (r"\displaystyle\int_{c_0}^{c}\frac{\mathrm{d}x}{x}", r"-k\displaystyle\int_0^t \mathrm{d}t'", "add up", "from the start to now"),
         (r"\ln\dfrac{c}{c_0}", r"-k\,t", "two areas", "one over x, and a rectangle"),
         (r"c", r"c_0\,\mathrm{e}^{-kt}", "undo ln", "back to the concentration"))


@figure("f1-07-separation", size=(FULL, 3.4), kind="drawing",
        alt="Five lines of a derivation. A red-brown column on the left holds what belongs to the concentration, a green one on the right "
            "what belongs to the time. The rule, separated, added up, the two areas, and the logarithm undone.")
def separation(c):
    top = 9.4
    c.polygon([(0, 1.75), (4.6, 1.75), (4.6, top), (0, top)], fill=tint(B, 0.88), color="none", width=0)
    c.polygon([(5.8, 1.75), (10.6, 1.75), (10.6, top), (5.8, top)], fill=tint(C, 0.88), color="none", width=0)
    c.text((2.3, 9.9), "concentration", color=B)
    c.text((8.2, 9.9), "time", color=C)
    for i, (left, right, name, how) in enumerate(LINES):
        y = 8.45 - 1.85 * i
        c.label((2.3, y), left, pos="center")
        c.label((5.2, y), "=", pos="center")
        c.label((8.2, y), right, pos="center")
        c.text((11.6, y + 0.3), f"{i + 1}. {name}", pos="right", gap=0)
        c.text((11.6, y - 0.4), how, pos="right", gap=0, color="muted")
    c.view(-0.1, 20.6, 0.2, 10.4)
