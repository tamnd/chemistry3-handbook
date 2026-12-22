"""P1, Chapter 10, fig:lew-five-steps. Formaldehyde in five steps; each frame counts the electrons it has used."""

from _p1_10 import BAD, CH2O, Dots, draw

from chb.figlib import FULL, figure

A = CH2O.atoms
STEPS = [("count", None, 0), ("order", Dots(A), 0), ("one pair each", Dots(A, {(0, 1): 1, (0, 2): 1, (0, 3): 1}), 6),
         ("fill outside", Dots(A, {(0, 1): 1, (0, 2): 1, (0, 3): 1}, [0, 6, 0, 0]), 12), ("mend the middle", CH2O, 12)]


@figure("p1-10-five-steps", size=(FULL, 2.35), panels=5, kind="structure",
        alt="Five frames for formaldehyde. 1: four plus six plus one plus one is twelve electrons. 2: C in the middle, O "
            "above it, one H on each side. 3: one line from C to each neighbour, six electrons used. 4: three lone pairs on O, "
            "twelve used, and C counts only six. 5: one lone pair of O has become a second line, and C counts eight.")
def five_steps(*panels):
    left = ("12 in hand", "12 left", "6 left", "0 left", "0 left")
    for i, (c, (name, d, used)) in enumerate(zip(panels, STEPS, strict=True)):
        c.fixed = 1.0
        c.view(-1.05, 1.05, -1.6, 1.35)
        c.caption = name
        assert d is None or d.electrons == used
        if d is None:
            for k, (w, n) in enumerate((("C", 4), ("O", 6), ("H", 1), ("H", 1))):
                c.text((-0.35, 1.05 - 0.42 * k), w, pos="center")
                c.text((0.35, 1.05 - 0.42 * k), str(n), pos="center")
        else:
            draw(c, d, (0, 0), bond=0.88, signs=False, bad=(0,) if i == 3 else ())
        if i == 3:
            assert d.around(0) == 6
            c.text((0.62, 0.14), "six", pos="center", color=BAD)
        if i == 4:
            assert d.full
        c.text((0, -1.4), left[i], pos="center")
