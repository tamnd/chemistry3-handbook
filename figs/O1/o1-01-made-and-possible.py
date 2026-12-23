"""O1, Chapter 1, fig:car-made. The registered substances beside a list of possible molecules with up to 17 atoms."""

from _o1_01 import CENTRE, STRUT, WRONG, page

from chb.figlib import FULL, figure

LIST, MADE = 166.4e9, 219e6
DOTS = round(LIST / MADE)
assert DOTS == 760


@figure("o1-01-made-and-possible", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A field of 760 pale dots in 16 rows, and one dark dot at the left with a ring round it. The dark dot stands for all registered substances, 219 million. "
            "The field stands for 166 billion possible molecules with up to 17 atoms.")
def made(c):
    page(c, FULL, 1.95)
    n = 0
    for col in range(48):
        for row in range(16):
            if n == DOTS:
                break
            c.circle((3.35 + 0.21 * col, 4.72 - 0.21 * row), 0.07, n=14, fill="#A9C4C4", color=None)
            n += 1
    assert n == 760
    c.circle((1.2, 3.1), 0.07, n=14, fill=WRONG, color=None)
    c.circle((1.2, 3.1), 0.3, color=WRONG, width=0.8)
    c.text((1.2, 2.35), STRUT + "registered:", color=WRONG)
    c.text((1.2, 1.88), STRUT + "219 million", color=WRONG)
    c.text((8.3, 1.02), STRUT + "possible, with no more than 17 atoms: 166 billion", color=CENTRE)
    c.text((6.73, 0.42), STRUT + "each dot: 219 million substances", color="mutedtext")
