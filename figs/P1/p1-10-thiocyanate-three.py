"""P1, Chapter 10, fig:lew-thiocyanate-three. Three drawings of SCN-, each with 16 electrons and full counts."""

from _p1_10 import BAD, MARK, SCN, draw

from chb.figlib import FULL, figure


@figure("p1-10-thiocyanate-three", size=(FULL, 1.1), panels=3, kind="structure",
        alt="Three drawings of the thiocyanate ion. First: S and C with a double bond, C and N with a double bond, one minus "
            "on N. Second: S and C with a single bond, C and N with a triple bond, one minus on S. Third: S and C with a "
            "triple bond, C and N with a single bond, a plus on S and two minus on N.")
def thiocyanate_three(*panels):
    words = ("minus on N", "minus on S", "large charges")
    for k, (c, d, w) in enumerate(zip(panels, SCN, words, strict=True)):
        assert d.electrons == 16 and d.full and sum(d.charges) == -1
        c.caption = w
        c.view(-0.4, 2.7, -0.45, 0.45)
        draw(c, d, (0.2, 0), bond=0.95, angles={2: [90, 0, 270, 45]} if k == 2 else {0: [90, 180, 270, 135]} if k == 1 else None)
