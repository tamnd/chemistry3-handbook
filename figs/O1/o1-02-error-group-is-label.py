"""O1, Chapter 2, fig:drw-error-label. The wrong idea "a group is a word to learn" beside the idea "a group is a place"."""

from _o1_02 import KINDS, STRUT, cross, has, hook, light, page, record, skeleton
from chb.figlib import FULL, figure

H = 2.2
MOL = has(record("propanoic-acid"), "acid")


@figure("o1-02-error-group-is-label", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left, with a cross: a card with the letters COOH and the words acid, learn it. Right, with a hook: the same group on a small "
            "molecule with three arrows: it holds water, it gives a proton, its carbon is poor in electrons.")
def error_label(c):
    page(c, FULL, H)
    c.segment((5.0, 0.4), (5.0, 5.2), color="light", width=0.8)
    c.rounded_rect(0.9, 2.0, 4.1, 4.2, 0.15, fill="white", color="muted", width=0.9)
    c.text((2.5, 3.45), r"$\mathrm{-COOH}$", size="large")
    c.text((2.5, 2.6), STRUT + "= acid. Learn it.", color="mutedtext")
    cross(c, 2.5, 1.0)
    d = light(c, skeleton(c, MOL, (7.0, 2.95), bond=0.95), r=0.26)
    red = KINDS["acid"].colour
    oxygen, hydroxyl, carbon = (d.atom(n) for n in (4, 5, 3))
    for p, at, y, words in ((hydroxyl, (0.45, 0.1), 4.3, "it gives a proton"), (carbon, (0.35, -0.1), 2.8, "it is poor in electrons"),
                            (oxygen, (0.4, 0.0), 1.6, "it holds water")):
        c.arrow((9.35, y), (p[0] + at[0], p[1] + at[1]), color=red, width=0.8)
        c.text((9.5, y), STRUT + words, pos="right", gap=0)
    hook(c, 7.0, 1.0)
