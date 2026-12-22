"""F2, Chapter 9, fig:tlc-ink-on-paper. A photograph of black ink on wet paper, by Oscar, 2008."""

from _f2_09 import page

from chb.figlib import FULL, figure, photo
from chb.figlib.tikz import MARK


@figure("f2-09-ink-on-paper", size=(FULL, 2.75), kind="photograph",
        alt="Photograph of a torn paper over a glass of water. The lower part is wet up to a ragged edge. Near the lower end is a small blue spot. "
            "At the wet edge above it are a red patch and, outside it, a green rim.")
def ink_on_paper(c):
    page(c, FULL, 2.75)
    img = photo.read("photos/ink-on-paper")
    q = photo.show(c, img, 8.0, at=(0.6, 6.9))
    for px, y, words in (((745, 232), 4.95, "edge of the water"), ((646, 258), 5.75, "green rim"), ((566, 186), 6.35, "red"), ((385, 514), 2.35, "blue, still at the start")):
        at, end = q.p(px), (8.95, y)
        c.segment(at, end, color="white", width=2.0, layer=MARK)
        c.segment(at, end, width=0.7, layer=MARK)
        c.point(at, r=1.5)
        c.text(end, words, pos="right", gap=2, size="footnotesize")
