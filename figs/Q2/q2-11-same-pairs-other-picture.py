"""Q2, Chapter 11, fig:chg-pairs. The same eight electrons after a turn of the orbitals by the rule of Boys."""

from _q2_11 import FULL, GREY, SMALL, lobes, look, orbital, page, words

from chb.figlib import figure


@figure("q2-11-same-pairs-other-picture", size=(FULL, 2.05), kind="orbital",
        alt="Four pictures of the same water molecule. Two have a large lobe along one bond to a hydrogen atom, one for the left and one for the right. The other two "
            "have a large lobe on the side without hydrogen, one pointing to the front and one to the back, like two ears.")
def fig(c):
    page(c, FULL, 2.05)
    view = look(38, 22, ((0, 1, 0), (0, 0, -1), (-1, 0, 0)))
    pairs = [orbital("pairs", i) for i in (2, 3, 4, 5)]
    bonds = sorted((k for k in pairs if max(abs(k[5]), abs(k[6])) > 0.3), key=lambda k: abs(k[6]) - abs(k[5]))
    ears = [k for k in pairs if max(abs(k[5]), abs(k[6])) < 0.3]
    assert len(bonds) == 2 and len(ears) == 2
    for k, x, name in zip(bonds + ears, (1.75, 5.1, 8.4, 11.75), ("a bond", "the other bond", "a lone pair", "the other lone pair")):
        lobes(c, k * (1 if k[1] > 0 else -1), (x, 3.0), 0.92, view)
        words(c, x, 0.75, name)
    words(c, 6.73, 0.2, "mixed from the orbitals of the levels, no new calculation", size=SMALL, color=GREY)
