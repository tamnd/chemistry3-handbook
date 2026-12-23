"""S2, Chapter 5, fig:stm-problem-which-are-drops. Five cards: fog, dark smoke, a cloud, dust, a breath in winter."""

from _s2 import SKY, Art, box, cards, cloud, page
from _s2_05 import breath, dust, field, fire, head

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-problem-which-are-drops", size=(FULL, 3.5), kind="drawing",
        alt="Five cards. A: a flat white cloud of fog on a green field with a tree. B: dark smoke over a fire of wood. C: a white cloud in the sky. D: brown dust behind a small "
            "cart. E: Sam with a hat breathes out, and a white cloud is before his mouth.")
def problem_which_are_drops(c):
    page(c, FULL, 3.5)
    a, b, d, e, f = cards(c, 3.5, "ABCDE", per=3)
    field(a, 1.5)
    fire(b.sub(s=0.9))
    sky = d.sub((0, 0.1))
    sky.shape(box(-1.45, 0.0, 1.45, 2.4, 0.12), SKY, None)
    cloud(sky.sub((0, 0.7), 1.05))
    dust(e.sub((0.1, 0.2), 0.95))
    m = head(c, f.T([(-0.6, 1.4)])[0], 0.62 * f.size)
    breath(Art(c, m.T([(0.28, 4.58)])[0], 0.95 * f.size), 2)
