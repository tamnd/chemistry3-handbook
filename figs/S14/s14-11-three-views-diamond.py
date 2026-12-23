"""S14, Chapter 11, fig:gia-three-views-diamond. Rough diamonds, a piece of the net, and the formula."""

from _s14_11 import STRUT, View, grown, paint

from chb.figlib import FULL, figure, photo
from chb.figlib import chem as ch


@figure("s14-11-three-views-diamond", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of diamond. What you see: small rough diamonds, yellow and clear. What the particles do: carbon atoms in a net, each with four neighbours, and lines that go on at the edge. "
            "What the symbols say: C(s), only a count, and no molecule of one atom.")
def three_views_diamond(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    photo.show(see, photo.read("photos/diamonds-rough"), width=9.0, at=(0.5, 9.2), bar=False, credit=False)
    see.fixed = 0.0
    see.text((5, 0.95), "rough stones")
    places, _, bonds, stubs = grown(2)
    paint(do, View(5, 5.6, 1.35, az=17, el=14), places, bonds, stubs, r=0.38, depth=(-3.4, 2.6))
    do.text((5, 0.95), "a net without an end")
    symbols.label((5, 6.4), r"\mathrm{C(s)}", pos="center", size="Large")
    symbols.text((5, 4.1), STRUT + "only carbon,")
    symbols.text((5, 3.0), STRUT + "no single molecule")
