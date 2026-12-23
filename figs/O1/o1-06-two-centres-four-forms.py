"""O1, Chapter 6, fig:mir-four-forms. The four forms of 2-bromo-3-chlorobutane, each with its two letters."""

from _o1_06 import CENTRE, mid, named, page, star, words

from chb.figlib import FULL, figure, molecules

FOUR = (("structures/2-bromo-3-chlorobutane-2r3r.yaml", "2R,3R"), ("structures/2-bromo-3-chlorobutane-2r3s.yaml", "2R,3S"),
        ("structures/2-bromo-3-chlorobutane-2s3r.yaml", "2S,3R"), ("structures/2-bromo-3-chlorobutane-2s3s.yaml", "2S,3S"))


@figure("o1-06-two-centres-four-forms", size=(FULL, 1.55), aspect="auto", kind="structure",
        alt="Four drawings of 2-bromo-3-chlorobutane with wedges at both centres: (2R,3R), (2R,3S), (2S,3R) and (2S,3S).")
def four(c):
    page(c, FULL, 1.55)
    for k, (path, letters) in enumerate(FOUR):
        x = 1.75 + 3.33 * k
        d = mid(c, molecules.structure(path), x, 2.35, 0.8)
        for n in (2, 4):
            assert d.mol.atoms[n - 1].stereo
            star(c, d.atom(n), 0.13, CENTRE)
        words(c, x, 0.4, named(letters))
    c.fixed = 0
