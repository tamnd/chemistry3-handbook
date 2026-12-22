"""F4, Chapter 7, fig:arr-length. The two-headed arrow that measures: a bond, a box and a gap of energy; and the one that does not."""

from _f4_arrows import INK, put
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure, molecules, tint

H = 1.85


@figure("f4-07-length-arrow", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four small drawings. First: hydrogen chloride with a two-headed arrow between two thin lines, 127.5 picometres. Second: a "
            "beaker with a two-headed arrow for the height of the water. Third: two levels of energy with an upright two-headed arrow "
            "between them, delta E. Fourth: the two drawings of the acetate ion with a two-headed arrow between them and no thin lines.")
def length_arrow(c):
    page(c, FULL, H)
    for x in (3.0, 5.6, 8.0):
        c.segment((x, 0.3), (x, 4.4), color="light", width=0.8)
    y = 2.5
    h, cl = 0.75, 2.1
    c.segment((h + 0.2, y), (cl - 0.27, y), width=0.8)
    molecules._letters(c, (h, y), "H")
    molecules._letters(c, (cl, y), "Cl")
    for x in (h, cl):
        c.segment((x, y + 0.3), (x, y + 1.1), color="muted", width=0.5)
    c.path([(h, y + 0.85), (cl, y + 0.85)], color=INK, width=0.9, arrow="<->")
    c.text(((h + cl) / 2, y + 1.35), "127.5 pm", pos="center")
    c.rounded_rect(3.5, 1.3, 4.6, 2.9, 0.05, color=None, fill=tint(INK, 0.8))
    c.path([(3.5, 3.6), (3.5, 1.3), (4.6, 1.3), (4.6, 3.6)], width=0.9)
    c.segment((4.6, 2.9), (5.05, 2.9), color="muted", width=0.5)
    c.segment((4.6, 1.3), (5.05, 1.3), color="muted", width=0.5)
    c.path([(4.88, 1.3), (4.88, 2.9)], color=INK, width=0.9, arrow="<->")
    c.label((5.22, 2.1), "h", pos="center")
    for e in (1.4, 3.4):
        c.segment((6.0, e), (7.3, e), width=1.4)
    c.path([(6.45, 1.4), (6.45, 3.4)], color=INK, width=0.9, arrow="<->")
    c.label((6.95, 2.4), r"\Delta E", pos="center")
    m = molecules.mechanism("mechanisms/ethanoate-two-drawings.yaml")
    d, _ = put(c, m, 1, 8.25, y, bond=0.66, arrows=False, letters=(1,))
    x = d.box[2] + 0.12
    c.path([(x, y), (x + 0.75, y)], color="ink", width=0.8, arrow="<->")
    put(c, m, 2, x + 0.87, y, bond=0.66, arrows=False, letters=(1,))
    for x, words in ((1.45, "a length"), (4.3, "a height"), (6.8, "a gap"), (10.7, "no length: two drawings")):
        c.text((x, 0.55), STRUT + words, pos="center", color="muted")
