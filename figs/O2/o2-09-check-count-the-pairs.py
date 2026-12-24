"""O2, Chapter 9, fig:bnz-check-pairs. Six rings with nitrogen, oxygen or sulfur."""

from _o2_09 import out, page, sticks, tag

from chb.figlib import FULL, figure

H = 1.4


@figure("o2-09-check-count-the-pairs", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six rings. A: a ring of six with one nitrogen atom. B: a ring of five with an NH group. C: a ring of five with an oxygen atom. D: a ring of five with a sulfur atom. E: a ring of "
            "five with an NH group and a second nitrogen atom. F: a ring of six with two nitrogen atoms opposite each other.")
def six(c):
    page(c, FULL, H)
    y = 1.3
    data = (("A", 6, (0, 2, 4), {0: "N"}), ("B", 5, (1, 3), {0: "N"}), ("C", 5, (1, 3), {0: "O"}), ("D", 5, (1, 3), {0: "S"}), ("E", 5, (1, 3), {0: "N", 2: "N"}), ("F", 6, (0, 2, 4), {0: "N", 3: "N"}))
    for k, (letter, n, d, atoms) in enumerate(data):
        x = 1.15 + 2.23 * k
        tag(c, x - 0.75, 3.15, letter)
        p = sticks(c, x, y, n, d, atoms, bondlength=0.78 if n == 6 else 0.86, width=1.2)
        if letter in "BE":
            out(c, p[0], (x, y), "H", 0.45, cut=0.2)
