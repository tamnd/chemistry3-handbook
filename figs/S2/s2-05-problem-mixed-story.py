"""S2, Chapter 5, fig:stm-problem-mixed-story. Four pictures in the wrong order: A a large cloud, B nothing, C Sam comes out, D a small cloud."""

from _s2 import SKY, Art, box, cards, page, thing
from _s2_05 import breath, head

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-problem-mixed-story", size=(FULL, 1.95), kind="drawing",
        alt="Four cards of Sam with a hat. A: a large white cloud is before his mouth. B: he stands outside, and no cloud is there. C: he comes out of a door, and no cloud is there "
            "yet. D: a small white cloud is before his mouth.")
def problem_mixed_story(c):
    page(c, FULL, 1.95)
    for name, a in zip("ABCD", cards(c, 1.95, "ABCD"), strict=True):
        a.shape(box(-1.42, -0.1, 1.42, 2.7, 0.12), SKY if name != "C" else "#FFF6E3", None)
        if name == "C":
            thing(a.sub((-0.5, 0.0), 1.02), "door", "wood")
        m = head(c, a.T([(-0.62 if name != "C" else 0.25, 1.32)])[0], 0.62 * a.size, mood="smile" if name in "BC" else "o")
        breath(Art(c, m.T([(0.28, 4.58)])[0], 0.95 * a.size), {"A": 2, "D": 1}.get(name, 0))
