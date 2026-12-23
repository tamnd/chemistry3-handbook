"""O1, Chapter 6, fig:mir-zero. Three tubes that all give zero on the scale: no hand, equal hands, and an angle too small to see."""

from _o1_06 import IN, ONE, OTHER, dial, grey, mid, page, tint, words

from chb.figlib import FULL, figure, molecules

SMALL = 2.4 * 1.0 * 0.05                                  # degrees: L-alanine in water, 0.05 g/mL, 10 cm


@figure("o1-06-zero-has-two-reasons", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A dial at zero with three lines from it. First: propan-2-ol, no molecule has a hand. Second: (R)- and (S)-2-bromobutane in equal parts, "
            "one undoes the other. Third, a warning: one hand of a substance with a small rotation, 0.12 degrees, and the scale does not show it.")
def zero(c):
    page(c, FULL, 2.7)
    dial(c, 1.35, 3.45, 0, r=0.95)
    words(c, 1.35, 2.1, "0° on the scale")
    assert abs(SMALL - 0.12) < 1e-9
    rows = ((5.7, IN, "no molecule has a hand", "propan-2-ol"), (3.45, ONE, "equal parts of both hands", "racemic 2-bromobutane"),
            (1.2, "#64748B", "one hand, but the angle is too small", "L-alanine in water, 0.05 g/mL: 0.12°"))
    for k, (y, col, head, below) in enumerate(rows):
        c.rounded_rect(3.5, y - 1.0, 13.35, y + 1.0, 0.1, fill=tint(col, 0.93), color=col, width=0.8, layer=0, dash="dashed" if k == 2 else "solid")
        c.path([(2.4, 3.45), (3.4, y)], color="muted", width=1.0, arrow="->")
        words(c, 7.6, y + 0.27, head, pos="right")
        grey(c, 7.6, y - 0.3, below, pos="right")
    mid(c, molecules.structure("structures/propan-2-ol.yaml"), 5.4, 5.7, 0.7)
    mid(c, molecules.structure("structures/2-bromobutane-r.yaml"), 4.6, 3.45, 0.55, color=ONE)
    mid(c, molecules.structure("structures/2-bromobutane-s.yaml"), 6.3, 3.45, 0.55, color=OTHER)
    c.circle((5.45, 1.2), 0.72, n=60, fill="white", color="muted", width=0.8)
    for a in range(-3, 4):
        c.segment((5.45 + 0.17 * a, 1.52), (5.45 + 0.17 * a, 1.78 if a % 3 == 0 else 1.68), color="ink", width=0.8)
    c.segment((5.45, 0.7), (5.466, 1.62), color="accent", width=1.4)
    c.fixed = 0
