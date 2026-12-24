"""I2, Chapter 5, fig:hue-cobalt-two. Cobalt(II) with six water and with four chloride, in three views."""

from _i2_05 import formula, glass
from _i2_complex import small, tetrahedron
from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("i2-05-tetrahedron-has-no-centre", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of two solutions of cobalt(II). What you see: a pink liquid and a deep blue liquid in closed vessels. What the particles do: a cobalt with six water, each across from another "
            "one, and a cobalt with four chloride, where nothing stands across. What the symbols say: the formulas with six water and with four chloride, and the strengths 5 and several "
            "hundred.")
def tetrahedron_has_no_centre(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    for x, hue, word in ((2.8, "#F2A9B8", "pink"), (7.2, "#1E40AF", "blue")):
        glass(see, x, 3.2, hue, 2.5, 4.4, 0.72)
        see.segment((x - 1.4, 7.6), (x + 1.4, 7.6), width=2.4)
        see.text((x, 1.5), word, pos="center", color="muted")
    see.text((5, 0.6), "closed vessels", pos="center", color="muted")
    small(do, 2.6, 5.2, ["H2O"] * 6, 1.45, 0.48, 0.42)
    tetrahedron(do, 7.4, 5.0, "", ["Cl"] * 4, 1.45, 0.48, 0.42, words=False)
    do.text((2.6, 1.5), "a centre", pos="center", color="muted")
    do.text((7.4, 1.5), "no centre", pos="center", color="muted")
    symbols.label((5, 7.4), formula(r"[Co(H_2O)_6]^{2+}"), pos="center", math=False)
    symbols.text((5, 6.3), "strength about 5", pos="center", color="muted")
    symbols.label((5, 4.2), formula(r"[CoCl_4]^{2-}"), pos="center", math=False)
    symbols.text((5, 3.1), "strength of", pos="center", color="muted")
    symbols.text((5, 2.2), "several hundred", pos="center", color="muted")
