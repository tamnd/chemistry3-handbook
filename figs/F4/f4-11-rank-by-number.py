"""F4, Chapter 11, fig:han-steps. The atoms that stand beside a centre most often, as steps with their atomic numbers."""

from _f4_11 import Z, disc, note, page

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("f4-11-rank-by-number", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A staircase from left to right with the atoms H 1, C 6, N 7, O 8, F 9, P 15, S 16, Cl 17, Br 35 and I 53. Each step is higher "
            "than the one before.")
def rank_by_number(c):
    page(c, FULL, 1.75)
    row = sorted(Z, key=Z.get)
    w = 1.2
    for k, s in enumerate(row):
        x, h = 0.75 + w * k, 0.75 + 0.235 * k
        c.path([(x, 0.62), (x + w, 0.62), (x + w, 0.62 + h), (x, 0.62 + h)], closed=True, fill=tint("accent", 0.88), color="muted", width=0.6)
        disc(c, (x + w / 2, 0.62 + h + 0.38), s, r=0.3)
        c.text((x + w / 2, 0.62 + h - 0.32), str(Z[s]))
    note(c, (0.75 + w * 5, 0.3), "atomic number: a higher step wins")
