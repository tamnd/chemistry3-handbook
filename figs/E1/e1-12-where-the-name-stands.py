"""E1, Chapter 12, fig:pil-where-the-name. An invented pack, and the four lines that count."""

from _e1 import page
from _e1_12 import ACTIVE, STRUT, tint, words

from chb.figlib import FILL, FULL, figure

COL = "#5B3E8C"
LINES = ((3.05, "substance A", "active ingredient: what it is"), (2.6, "500 mg", "strength: how much is in one tablet"), (2.15, "20 film-coated tablets", "form: what kind of tablet"),
         (1.11, "Contains substance A.", ""), (0.69, "No other product with it", ""), (0.27, "at the same time.", ""))


@figure("e1-12-where-the-name-stands", size=(FULL, 2.0), kind="drawing",
        alt="An invented pack with the large name Hoppsan. Below it in small letters: substance A, 500 mg, 20 film-coated tablets, and a warning not to take another product with substance A. A line "
            "goes from each to its meaning.")
def where(c):
    page(c, FULL, 2.0)
    c.rounded_rect(0.2, 0.02, 5.6, 4.95, 0.05, color=COL, width=1.1, fill="white", layer=FILL)
    c.rounded_rect(0.3, 3.4, 5.5, 4.85, 0.08, color=None, fill=tint(COL, 0.75), layer=FILL)
    c.text((2.9, 4.12), r"\Huge Hoppsan", pos="center", color=COL)
    for k, (y, t, say) in enumerate(LINES):
        if k < 3:
            c.path([(0.3, y - 0.2), (5.5, y - 0.2), (5.5, y + 0.2), (0.3, y + 0.2)], closed=True, color=None, fill=tint(COL, 0.88), layer=FILL)
        c.text((0.4, y), STRUT + t, pos="right", gap=0)
        if say:
            c.segment((5.65, y), (6.5, y), color="muted", width=0.7)
            words(c, 6.65, y, say, pos="right", color=ACTIVE if k == 0 else "ink")
    c.path([(0.3, 0.05), (5.5, 0.05), (5.5, 1.37), (0.3, 1.37)], closed=True, color="#B3471B", width=0.9)
    c.segment((5.65, 0.63), (6.5, 0.63), color="muted", width=0.7)
    words(c, 6.65, 0.84, "warning: the same substance in two", pos="right", color="#B3471B")
    words(c, 6.65, 0.42, "products adds up", pos="right", color="#B3471B")
    c.segment((5.65, 4.12), (6.5, 4.12), color="muted", width=0.7)
    words(c, 6.65, 4.12, "brand: made to be remembered", pos="right", color="mutedtext")
    words(c, 5.45, 1.65, "example", pos="left", color="mutedtext")
