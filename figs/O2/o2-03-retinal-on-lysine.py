"""O2, Chapter 3, fig:imi-pocket. Retinal on lysine 296 and the end of glutamate 113, from the crystal 1U19. The still twin of
interactive/retinal-on-lysine."""

from _o2_03 import FILL, FULL, IN, POCKET, RICH, TIES, figure, lines, models, np, page, solid, tint

COLOURS = "real"
H = 2.75
SCALE, AT = 0.56, (5.0, 4.4)


@figure("o2-03-retinal-on-lysine", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="A model of retinal with its ring on the left and its bent chain going right. At its end a double bond, with a coloured band behind it, "
            "joins it to the nitrogen atom of lysine 296, whose side chain goes down. A dashed line goes from the nitrogen atom to an oxygen atom of "
            "glutamate 113 at the right: 3.5 angstroms.")
def pocket(c):
    page(c, FULL, H)
    p = [models._place(np.array(a[1:]), 0, 0, AT, SCALE)[0] for a in POCKET]
    c.segment(tuple(p[17]), tuple(p[20]), color=tint(IN, 0.6), width=17, layer=FILL)
    c.segment(tuple(p[20]), tuple(p[30]), color="ink", width=1.1, dash="dashed")
    models.molecule(c, solid(POCKET, TIES), 0, 0, SCALE, at=AT)
    lines(c, p[12][0] + 0.5, p[12][1] + 1.0, ("retinal",), "ink")
    lines(c, p[20][0] - 0.35, p[20][1] - 0.45, ("C=N",), IN, "left")
    lines(c, p[24][0] + 0.75, p[24][1] + 0.3, ("lysine 296",), "ink", "right")
    lines(c, p[26][0] - 0.2, p[26][1] + 0.65, ("glutamate 113",), RICH)
    m = (p[20] + p[30]) / 2
    lines(c, m[0] + 0.5, m[1] - 0.35, ("3.5 Å",), "ink", "right")
