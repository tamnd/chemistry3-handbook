"""I2, Chapter 9, fig:hsb-guess. Three cards of the sixteen. The moving figure is interactive/guess-the-partner."""

from _i2_09 import FIRST, HARD, METAL, MIDDLE, SOFT, STEP, STRUT, ion, page, signed, tint

from chb.figlib import FULL, figure

CARDS = (("Al3+", HARD, "fluoride only: 7.00", "oxygen"), ("Zn2+", MIDDLE, "", "sulfur"), ("Hg2+", SOFT, "", "sulfur"))


@figure("i2-09-guess-the-partner", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three cards. Aluminium: only a number for fluoride, 7.00, and the ore has oxygen. Zinc: the step from fluoride to chloride is minus 0.90, and the ore has sulfur. "
            "Mercury: the step is plus 5.73, the ore has sulfur, and it is poisonous.")
def guess(c):
    page(c, FULL, 1.75)
    assert FIRST["Al3+"] == {"F": 7.0}
    for k, (m, hue, words, ore) in enumerate(CARDS):
        x = 0.1 + 4.48 * k
        c.rounded_rect(x, 0.15, x + 4.3, 4.3, 0.12, color=METAL, width=1.0, fill="white")
        c.circle((x + 0.75, 3.55), 0.5, fill=tint(hue, 0.75), color=hue, width=1.2)
        c.label((x + 0.75, 3.55), ion(m), pos="center", gap=0)
        c.text((x + 1.5, 3.55), STRUT + "your guess: ?", pos="right", gap=0, color="mutedtext")
        c.text((x + 0.25, 2.55), STRUT + (words or r"$\mathrm{F \to Cl}$: $" + signed(STEP[m]) + "$"), pos="right", gap=0)
        c.text((x + 0.25, 1.85), STRUT + "in its ore: " + ore, pos="right", gap=0)
        if m == "Hg2+":
            c.text((x + 0.25, 1.15), STRUT + "poisonous, only data here", pos="right", gap=0, color="#9F1239")
    c.text((4.83, 1.15), STRUT + "the rule has no guess", pos="right", gap=0, color="mutedtext")
    c.text((0.35, 1.15), STRUT + "as the rule says", pos="right", gap=0, color="mutedtext")
    c.text((9.31, 0.55), STRUT + "as the rule says", pos="right", gap=0, color="mutedtext")
