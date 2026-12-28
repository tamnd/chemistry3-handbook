"""M3, Chapter 13. How to read the face of a bar that broke in fatigue."""

from _m3 import CRACK, LINE, MARK, page, says, words
from _m3_13 import face

from chb.figlib import FULL, figure


@figure("m3-13-rings-on-a-face", size=(FULL, 3.0), kind="drawing",
        alt="A large round broken face. At the lower edge a red point is the start of the crack. A dark smooth part with seven "
            "curved lines spreads from it over a little more than half of the face. The rough bright rest at the top broke at once. "
            "Three labels point at the start, at the curves and at the last part.")
def views(c):
    page(c, FULL, 3.0)
    face(c, 6.7, 3.95, 3.15, start=-100, depth=1.2, rings=7, seed=8)
    words(c, 2.45, 6.1, [r"\textbf{the last part}", "rough: it broke", "all at once"])
    c.path([(3.5, 6.1), (5.6, 5.95)], arrow="->", color=LINE, width=1.1)
    words(c, 11.65, 4.3, [r"\textbf{the curves}", "here the crack rested,", "or the load changed"])
    c.path([(10.1, 3.45), (7.9, 3.0)], arrow="->", color=LINE, width=1.1, layer=MARK)
    words(c, 2.45, 2.2, [r"\textbf{the start}", "a scratch, a pore,", "a sharp corner"], colour=CRACK)
    c.path([(3.65, 1.65), (6.0, 0.9)], arrow="->", color=CRACK, width=1.1, layer=MARK)
    says(c, 13.2, 0.25, "drawn")
