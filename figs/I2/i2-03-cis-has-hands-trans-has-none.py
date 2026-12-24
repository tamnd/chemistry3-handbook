"""I2, Chapter 3, fig:cis-cis-hands. The violet ion and its mirror image, and the green ion with a mirror plane."""

from _i2_03 import BACK, LEFT, RIGHTHAND, green, page, panel, tint, violet

from chb.figlib import FULL, figure


@figure("i2-03-cis-has-hands-trans-has-none", size=(FULL, 2.45), aspect="auto", kind="molecule-3d",
        alt="On the left the ion with two chlorides side by side and its mirror image, with a dashed mirror line between them. They are two hands. On the right "
            "the ion with the chlorides above and below. A green plane through all four nitrogen atoms is its mirror, so it has no hands.")
def cis_has_hands_trans_has_none(c):
    page(c, FULL, 2.45)
    panel(c, 0.1, 0.1, 8.65, 6.1)
    panel(c, 8.9, 0.1, 13.36, 6.1)
    c.segment((4.38, 1.2), (4.38, 5.75), color="mutedtext", width=1.0, dash="dashed")
    for x, flip in ((2.25, True), (6.5, False)):
        word = violet(c, x, 3.6, s=1.45, r=0.32, flip=flip, colour=LEFT if flip else RIGHTHAND)
        assert word == ("Λ" if flip else "Δ")
        c.text((x, 1.15), rf"\strut\textbf{{{word}}}", gap=0, color=RIGHTHAND if word == "Δ" else LEFT)
    c.text((4.38, 0.55), r"\strut neighbours: two hands", gap=0)
    x, y, s = 11.13, 3.6, 1.45
    c.polygon([(x + a * 1.33 * s, y + b * 0.72 * s) for a, b in ((-1.02, -0.86), (1.02, -0.86), (1.02, 0.86), (-1.02, 0.86))], fill=tint("#0F766E", 0.8),
              color="accent", width=0.8, layer=BACK)
    green(c, x, y, s=s, r=0.32)
    c.text((x, 0.55), r"\strut across: a mirror", gap=0)
