"""O2, Chapter 10, fig:dir-thyroid. Tyrosine in a protein with no, one and two iodine atoms."""

from _o2 import page
from _o2_10 import IN, Ring, arrow, line, say, to_letter, wavy

from chb.figlib import FULL, figure

H = 2.7
B = 0.6


def tyrosine(c, x, y, iodine):
    r = Ring(c, x, y, B)
    r.guest(1, "OH")
    for k in iodine:
        r.guest(k, "I", IN, 1.1)
    a = r.out(4)
    b = a + B * r.unit(3)
    line(c, r[4], a, b)
    n = b + B * r.unit(2)
    d = b + B * r.unit(4)
    line(c, b, d)
    to_letter(c, b, n, "NH")
    wavy(c, n + (0.5, 0.05), n + (1.15, 0.2))
    to_letter(c, d, d + B * r.unit(5), "O", double=True, side="left")
    wavy(c, d, d + 1.1 * B * r.unit(3))


@figure("o2-10-ring-of-an-amino-acid", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three drawings of tyrosine, a ring with OH at the top and the chain of a protein at the bottom. The first has no iodine atom, the second has one beside the OH, the third has one on each side of the OH.")
def thyroid(c):
    page(c, FULL, H)
    for k, (x, iodine, words) in enumerate(((1.5, (), "tyrosine"), (6.2, (2,), "one iodine atom"), (10.9, (2, 6), "two iodine atoms"))):
        tyrosine(c, x, 4.6, iodine)
        say(c, x + 0.3, 0.3, words)
        if k:
            arrow(c, (x - 2.35, 4.6), (x - 1.45, 4.6))
