"""O1, Chapter 11, fig:cjg-levels. The step from the highest full level to the lowest empty one for four rows of double bonds."""

from _o1_11 import CAROTENE, FIRST, PLAIN, SECOND, page, per_mole, words

from chb.figlib import FULL, figure

H = 2.9
ROWS = [(n, nm) for n, nm in (*sorted(PLAIN.items()), *CAROTENE.items())]
assert [round(per_mole(nm)) for _, nm in ROWS] == [551, 464, 413, 265] and [round(per_mole(v)) for v in (400, 700)] == [299, 171]


@figure("o1-11-row-of-levels", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four pairs of levels, a full one below and an empty one above. The step is 551 kilojoules per mole for two double bonds, 464 for three, 413 for "
            "four and 265 for eleven. A strip from 171 to 299 marks the light that eyes see. Only the last empty level lies in it.")
def levels(c):
    page(c, FULL, H)
    floor, per = 1.35, 5.3 / 580
    c.rounded_rect(1.0, floor + 171 * per, 13.2, floor + 299 * per, 0.02, fill="#F3F4F6", color="muted", width=0.5)
    words(c, 9.12, floor + 197 * per, "light that eyes see", "mutedtext", "right")
    c.segment((1.0, floor), (13.2, floor), color="muted", width=0.5)
    for x, (n, nm) in zip((2.1, 5.3, 8.5, 11.7), ROWS, strict=True):
        e = per_mole(nm)
        c.segment((x - 0.7, floor), (x + 0.7, floor), color="ink", width=2.2)
        c.segment((x - 0.7, floor + e * per), (x + 0.7, floor + e * per), color=FIRST, width=2.2)
        for dx in (-0.2, 0.2):
            c.circle((x + dx, floor), 0.09, fill="ink", color="ink")
        c.path([(x + 0.45, floor + 0.08), (x + 0.45, floor + e * per - 0.05)], color=SECOND, width=1.0, arrow="->")
        words(c, x + 0.6, floor + (100 if n < 11 else 90) * per, f"{e:.0f}", SECOND, "right")
        words(c, x, 0.85, f"{n} double bonds")
        words(c, x, 0.4, f"{nm} nm", "mutedtext")
    words(c, 0.75, floor, "full", "ink", "left")
    words(c, 13.2, floor + 560 * per, "steps in kJ/mol", SECOND, "left")
