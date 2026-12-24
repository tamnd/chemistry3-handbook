"""O2, Chapter 14, fig:ser-check-holder. One acetyl group in four stations."""

from _o2_14 import CENTRE, NOTE, floor, general, mark, page, serine, tag, way, words

from chb.figlib import FULL, figure

H = 2.35
R3 = 0.866
RING = {4: (0, 0), 5: (0, -1), 6: (-R3, -1.5), 7: (-2 * R3, -1), 8: (-2 * R3, 0), 9: (-R3, 0.5), 10: (-R3, 1.5), 11: (-2 * R3, 2), 12: (0, 2), 3: (R3, 0.5),
        2: (2 * R3, 0), 13: (2 * R3, -1), 1: (3 * R3, 0.5)}
WHOLE = "[CH3:1][C:2](=[O:13])[O:3][C:4]1=[CH:5][CH:6]=[CH:7][CH:8]=[C:9]1[C:10](=[O:11])[OH:12]"


@figure("o2-14-check-who-holds-it-now", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four numbered stations with the same teal carbon atom. 1: aspirin. 2: an acetyl group on the oxygen atom of serine 530, on a violet floor. 3: acetic acid. 4: the acetyl group on "
            "serine 530 again, with a small calendar.")
def stations(c):
    page(c, FULL, H)
    b = 0.66
    for k, x in enumerate((0.4, 4.6, 8.0, 10.75)):
        tag(c, x, 5.55, str(k + 1))
    _, at = general(c, WHOLE, RING, 1.6, 2.75, bond=b, anchor=4)
    mark(c, at(2), CENTRE, k=0.6, r=0.24)
    for x in (5.6, 11.55):
        floor(c, x - 1.25, x + 1.6, 1.25, 0.8, name="serine 530")
        _, at = serine(c, x, 2.15, b, acyl="CH3" if False else "")
        mark(c, at(2), CENTRE, k=0.6, r=0.24)
    _, at = general(c, "[CH3:1][C:2](=[O:3])[OH:4]", {1: (-R3, -0.5), 2: (0, 0), 3: (0, 1), 4: (R3, -0.5)}, 8.7, 2.8, bond=b, anchor=2)
    mark(c, at(2), CENTRE, k=0.6, r=0.24)
    x, y = 12.4, 4.55
    c.rounded_rect(x - 0.55, y - 0.45, x + 0.55, y + 0.5, 0.06, fill="white", color=NOTE, width=1.0)
    c.path([(x - 0.55, y + 0.25), (x + 0.55, y + 0.25)], color=NOTE, width=1.0)
    for j in range(5):
        c.path([(x - 0.4 + 0.2 * j - 0.05, y - 0.1), (x - 0.4 + 0.2 * j + 0.05, y + 0.1)], color=NOTE, width=1.0)
    words(c, x, y - 0.28, "days") if False else None
    assert way
