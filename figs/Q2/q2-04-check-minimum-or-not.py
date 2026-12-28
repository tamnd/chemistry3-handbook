"""Q2, Chapter 4, fig:min-check-minimum. Four invented lists of wavenumbers for the question which end is a minimum."""
from _q2_04 import FULL, STRUT, card, figure, lines, num, page

LISTS = (("A", "water", "bent", (1650, 3810, 3920)), ("B", "ammonia", "", (-890, 1590, 1590, 3560, 3720, 3720)),
         ("C", "carbon dioxide", "straight", (680, 680, 1370, 2410)), ("D", "ammonia", "", (1070, 1690, 1690, 3480, 3610)))


@figure("q2-04-check-minimum-or-not", size=(FULL, 1.95), kind="drawing",
        alt="Four cards. A, water, bent: 1650, 3810, 3920. B, ammonia: minus 890, 1590, 1590, 3560, 3720, 3720. C, carbon dioxide, straight: 680, 680, 1370, 2410. D, ammonia: 1070, 1690, 1690, 3480, 3610.")
def drawing(c):
    page(c, FULL, 1.95)
    for i, (name, molecule, form, waves) in enumerate(LISTS):
        x = 0.25 + 3.3 * i
        card(c, x, 0.35, x + 3.05, 4.55, color="ink", width=0.9)
        c.text((x + 0.3, 4.15), STRUT + name, gap=0)
        lines(c, x + 1.65, 4.15, molecule + (f"," if form else ""), *((form,) if form else ()))
        for k, w in enumerate(waves):
            c.text((x + (1.45 if k < 3 else 2.65), 2.75 - 0.6 * (k % 3)), STRUT + num(w, 0), pos="left", gap=0)
