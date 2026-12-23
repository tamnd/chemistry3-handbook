"""O1, Chapter 6, fig:mir-three-forms. The three forms of 2,3-dibromobutane as a triangle."""

from _o1_06 import IN, OTHER, grey, link, mid, named, page, words

from chb.figlib import FULL, figure, molecules


@figure("o1-06-three-forms-not-four", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Above, (2R,3R)- and (2S,3S)-2,3-dibromobutane with a thick arrow between them: enantiomers. Below, the meso form, with thin arrows to "
            "both: diastereomers. The meso form drawn from the left is the same as drawn from the right.")
def three(c):
    page(c, FULL, 2.75)
    at = {}
    for x, y, path, text in ((2.6, 5.2, "structures/2-3-dibromobutane-2r3r.yaml", named("2R,3R")),
                             (10.85, 5.2, "structures/2-3-dibromobutane-2s3s.yaml", named("2S,3S")),
                             (6.73, 2.05, "structures/2-3-dibromobutane-meso.yaml", "meso: " + named("2R,3S") + " = " + named("2S,3R"))):
        mid(c, molecules.structure(path), x, y, 0.8)
        words(c, x, y - 1.6, text)
        at[x] = (x, y, 3.0, 2.4)
    link(c, at[2.6], at[10.85], "enantiomers", colour=OTHER, width=2.0, back=True)
    for x in (2.6, 10.85):
        link(c, (x, 4.2, 3.2, 1.6), (6.73, 2.05, 3.0, 2.2), colour=IN, width=1.1, dash="dashed", back=True)
    words(c, 2.1, 2.2, "diastereomers", IN)
    words(c, 11.35, 2.2, "diastereomers", IN)
    grey(c, 6.73, 3.7, "a mirror plane inside")
    c.fixed = 0
