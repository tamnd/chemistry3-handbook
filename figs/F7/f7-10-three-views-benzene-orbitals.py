"""F7, Chapter 10, fig:cmb-three-views. Benzene in a closed bottle, as a ring, and as six rows of signs."""

from _f7 import page
from _f7_02 import read, show
from _f7_10 import TURN, beads

from chb.figlib import FULL, figure, photo

ROWS6 = [(1, -1, 1, -1, 1, -1), (0, 1, -1, 0, 1, -1), (2, -1, -1, 2, -1, -1), (0, 1, 1, 0, -1, -1), (2, 1, -1, -2, -1, 1), (1, 1, 1, 1, 1, 1)]


@figure("f7-10-three-views-benzene-orbitals", size=(FULL, 2.5), kind="three-views",
        alt="Three views of benzene. What you see: a photograph of a closed bottle of benzene with a label. What the particles do: a flat ring of six carbon atoms, each with one hydrogen atom. What the symbols say: six small rings in four floors, one, two, two and one, with plus and minus on the atoms.")
def views(c):
    page(c, FULL, 2.5)
    for x, words in ((2.0, "what you see"), (6.4, "what the particles do"), (11.1, "what the symbols say")):
        c.text((x, 6.0), words)
    p = photo.read("photos/benzene-bottle")
    w = min(3.6, 5.2 * p.width / p.height)
    photo.show(c, p, width=w, at=(2.0 - w / 2, 5.5), bar=False, credit=False)
    show(c, read("benzene"), (12, 28, 0.6, (6.4, 2.95)), [])
    floor = [[ROWS6[0]], ROWS6[1:3], ROWS6[3:5], [ROWS6[5]]]
    for k, sets in enumerate(floor):
        for j, values in enumerate(sets):
            at = (11.1 + (1.7 * (j - 0.5) if len(sets) > 1 else 0), 4.95 - 1.35 * k)
            beads(c, at, 0.42, values, big=0.19, size="tiny", words=["+" if x > 0 else "-" for x in values], top=1.6)
    c.arrow((9.2, 0.7), (9.2, 5.2), color="muted", width=0.9)
    c.label((9.05, 5.2), "E", pos="left", gap=0, color=TURN)
