"""S14, Chapter 4, fig:shr-count-first-then-draw. Trichloromethane in the four steps, with the electrons that are left."""

from _s14_04 import CHCL3, MARK, Dots, draw, page, words
from chb.figlib import FULL, figure, tint

A = CHCL3.atoms
JOIN = Dots(A, CHCL3.bonds)
OUTSIDE = Dots(A, CHCL3.bonds, [0, 6, 6, 6, 0])
STEPS = [("1. Count", None), ("2. Join", JOIN), ("3. Fill the outside", OUTSIDE), ("4. Fill the middle", CHCL3)]
LEFT = [26, 18, 0, 0]
assert [CHCL3.brought - (d.drawn if d else 0) for _, d in STEPS] == LEFT


@figure("s14-04-count-first-then-draw", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Four steps for trichloromethane. 1, count: C 4, H 1 and three times Cl 7 are 26 electrons. 2, join: carbon in the "
            "middle with a line to H and to each Cl, 18 left. 3, fill the outside: three lone pairs on each Cl, 0 left. 4, fill the "
            "middle: carbon has eight already, 0 left.")
def count_first(c):
    page(c, FULL, 2.1)
    w = 2.54 * FULL / 4
    for k, ((name, d), n) in enumerate(zip(STEPS, LEFT, strict=True)):
        x = w * (k + 0.5)
        words(c, (x, 5.05), name)
        if d is None:
            for j, t in enumerate((r"\mathrm{C}\quad 4", r"\mathrm{H}\quad 1", r"\mathrm{Cl}\quad 7", r"\mathrm{Cl}\quad 7", r"\mathrm{Cl}\quad 7")):
                c.label((x, 4.25 - 0.5 * j), t, pos="center")
        else:
            draw(c, d, (x, 3.05), bond=0.98, light=(0,) if k == 3 else ())
        c.rounded_rect(x - 0.95, 0.2, x + 0.95, 0.78, 0.08, color=MARK, width=0.7, fill=tint(MARK, 0.88))
        words(c, (x, 0.49), f"{n} left" if k else f"{n} in hand")
        if k:
            c.arrow((x - w / 2 - 0.17, 0.49), (x - w / 2 + 0.17, 0.49), color="muted", width=0.9)
