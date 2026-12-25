"""F7, Chapter 7, fig:apt-two-two-two. The six forms of an octahedron with two corners of each of three colours."""

from _f7_07 import MIRROR, POINT, after, heaps, octahedron, page, places
from _f7_groups import mirror

from chb.figlib import FULL, figure


def pairs(word):
    """The colours that stand opposite themselves."""
    return [x for x in "RBG" if [word[k] == word[5 - k] == x for k in range(3)].count(True)]


@figure("f7-07-two-two-two", size=(FULL, 3.2), kind="drawing",
        alt="Six octahedra with two red, two blue and two green corners. In the first each colour stands opposite itself. In the next three only one colour does: red, blue or green. In the last two no colour does. A broken orange line stands between these two, and each is the mirror picture of the other.")
def six(c):
    page(c, FULL, 3.2)
    found = heaps("RRBBGG")
    assert len(found) == 6
    order = [next(h for h in found if len(pairs(h[0])) == 3)] + [next(h for h in found if pairs(h[0]) == [x]) for x in "RBG"]
    hands = [h for h in found if not pairs(h[0])]
    assert len(hands) == 2
    word = "RBGRGB"
    image = after(word, places(mirror((0, 1, 0)), POINT))
    assert {word in hands[0], image in hands[0]} == {True, False}
    words = [next(w for w in h if w[0] == w[5] == x) if x else h[0] for h, x in zip(order, ("R", "R", "B", "G"), strict=True)] + [word, image]
    size = [len(next(h for h in found if w in h)) for w in words]
    assert sum(size) == 90
    for k, w in enumerate(words):
        at = (2.3 + 4.43 * (k % 3), 6.3 - 4.0 * (k // 3))
        octahedron(c, (-16 if k == 5 else 16, 14, 1.22, at), w, r=0.25)
        c.text((at[0], at[1] - 1.75), f"{size[k]} drawings", size="small")
    x = 2.3 + 1.5 * 4.43
    c.segment((x, 0.4), (x, 3.95), color=MIRROR, width=1.5, dash="dashed")
