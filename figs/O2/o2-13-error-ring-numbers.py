"""O2, Chapter 13, fig:sug-error-numbers. The number 1 at the wrong corner, and the same ring with the right numbers."""

from _o2_13 import CENTRE, WRONG, Flat, disc, page, panel, say

from chb.figlib import FULL, figure

H = 2.2


@figure("o2-13-error-ring-numbers", size=(FULL, H), aspect="auto", kind="structure",
        alt="The same flat ring of β-glucose two times. Left, wrong: the number 1 is at the corner with CH2OH, and the numbers go on to the left. This corner has one oxygen atom. Right: the number 1 is at the corner with OH and the oxygen atom of the ring. This corner has two oxygen atoms.")
def error(c):
    page(c, FULL, H)
    for x, colour, words, count in ((3.4, WRONG, "wrong", "one oxygen atom at the marked corner"), (10.05, CENTRE, "right", "two oxygen atoms at the marked corner")):
        panel(c, x - 3.25, 0.05, x + 3.25, 5.5, colour)
        r = Flat(c, x, 3.05, "glc", "b", 1.12, mark=False, numbers=words == "right")
        if words == "wrong":
            r.put_numbers({5: 1, 4: 2, 3: 3, 2: 4, 1: 5})
        disc(c, r[5 if words == "wrong" else 1], colour)
        say(c, x - 3.05, 5.15, words, colour, "right")
        say(c, x, 0.45, count, colour)
