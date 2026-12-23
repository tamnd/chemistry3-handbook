"""O1, Chapter 6, fig:mir-three-things. Limonene and ibuprofen in both hands: the drawing, the letter and the sign, each in its own row."""

from _o1_06 import IN, LIGHT, ONE, dial, grey, mid, page, sweep, tint, words

from chb.figlib import FULL, figure, molecules

FOUR = (("structures/limonene-r.yaml", "limonene", "R", 1), ("structures/limonene-s.yaml", "limonene", "S", -1),
        ("structures/ibuprofen-s.yaml", "ibuprofen", "S", 1), ("structures/ibuprofen-r.yaml", "ibuprofen", "R", -1))


@figure("o1-06-three-separate-things", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="Four columns. (R)-limonene turns light with the clock, (S)-limonene against it. (S)-ibuprofen turns light with the clock, (R)-ibuprofen "
            "against it. The rows are: the hand as a drawing with a wedge, the letter from a rule, and the sign from a measurement.")
def things(c):
    page(c, FULL, 2.8)
    for y0, y1 in ((3.35, 6.3), (2.2, 3.2), (0.2, 2.05)):
        c.rounded_rect(0.05, y0, 13.4, y1, 0.08, fill=tint("#64748B", 0.93), color=None, layer=0)
    for y, lines in ((4.8, ("the hand", "what it is")), (2.7, ("the letter", "from a rule")), (1.1, ("the sign", "from a tube"))):
        words(c, 0.2, y + 0.22, lines[0], pos="right")
        grey(c, 0.2, y - 0.24, lines[1], pos="right")
    for k, (path, name, letter, sign) in enumerate(FOUR):
        x = 3.35 + 2.68 * k + (0.1 if k > 1 else 0)
        mid(c, molecules.structure(path), x, 4.75, 0.5 if name == "limonene" else 0.38)
        words(c, x, 6.6, name)
        words(c, x, 2.7, rf"\Large (\emph{{{letter}}})", IN if letter == "R" else ONE)
        dial(c, x - 0.35, 1.1, 25 * sign, r=0.55, ghost=0)
        sweep(c, x - 0.35, 1.1, 0.68, 0, 25 * sign)
        words(c, x + 0.7, 1.1, r"\Large (+)" if sign > 0 else r"\Large ($-$)", LIGHT)
    c.segment((7.42, 0.2), (7.42, 6.85), color="muted", width=0.8, dash="dashed")
    c.fixed = 0
