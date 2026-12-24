"""O2, Chapter 9, fig:bnz-check-gap. Three rings of seven carbon atoms with their heats."""

from _o2_09 import OUT, SEVEN, page, sticks, words

from chb.figlib import FULL, figure

H = 1.65


@figure("o2-09-check-compute-the-gap", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rings of seven carbon atoms: cycloheptene with 108.9, cyclohepta-1,3-diene with 212.4 and cyclohepta-1,3,5-triene with 301.7 kJ/mol. In the last ring one corner has "
            "only single bonds.")
def seven(c):
    page(c, FULL, H)
    names = ("cycloheptene", "cyclohepta-1,3-diene", "cyclohepta-1,3,5-triene")
    for x, n, d, (h, _) in zip((2.2, 6.7, 11.2), names, ((3,), (2, 4), (1, 3, 5)), SEVEN.values(), strict=True):
        sticks(c, x, 2.9, 7, d, bondlength=0.95)
        words(c, x, 1.15, n)
        words(c, x, 0.55, f"{h} kJ/mol", OUT)
