"""F2, Chapter 5, fig:mak-problem-label. A glass bottle with a label that says nearly nothing, and an empty label for the answer."""

from _f2_05 import PALE, STEEL, WATER, tint
from _f2_label import card

from chb.figlib import WIDE, figure


@figure("f2-05-problem-label", size=(WIDE, 2.9), kind="drawing",
        alt="A bottle of glass with a clear liquid. Its label has only two words, NaOH and new. Beside it is an empty label with six numbered lines.")
def bottle(c):
    c.view(-3.6, 12.0, -0.4, 9.5)
    c.segment((-3.4, 0), (3.4, 0), color=STEEL, width=1.6)
    c.path([(-2.7, 0), (2.7, 0), (2.7, 5.4), (-2.7, 5.4)], closed=True, color=None, fill=PALE)
    c.segment((-2.7, 5.4), (2.7, 5.4), color=WATER, width=0.8)
    c.path([(-1.1, 8.0), (-1.1, 7.2), (-2.7, 6.2), (-2.7, 0), (2.7, 0), (2.7, 6.2), (1.1, 7.2), (1.1, 8.0)], width=1.2)
    c.segment((-2.35, 5.0), (-2.35, 0.6), color="white", width=1.8)
    c.rounded_rect(-1.3, 7.7, 1.3, 8.7, 0.12, fill=tint(STEEL, 0.4), width=0.8)
    c.rounded_rect(-2.0, 1.2, 2.2, 4.2, 0.12, fill="white", color=STEEL, width=0.8)
    c.text((0.1, 3.2), r"$\mathrm{NaOH}$", size="Large", gap=0)
    c.text((0.1, 2.0), "new", size="Large", gap=0)
    card(c, 4.6, 0.4, 11.8, 8.3, color=STEEL, width=1.1)
    for i in range(6):
        y = 7.15 - 1.2 * i
        c.text((5.15, y), f"{i + 1}", gap=0, color="muted")
        c.segment((5.6, y - 0.25), (11.3, y - 0.25), color="light", width=0.9)
    c.text((8.2, 8.45), "your label", pos="above", gap=1)
