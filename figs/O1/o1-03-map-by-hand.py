"""O1, Chapter 3, fig:whe-by-hand. Methanol in three steps: the structure, the rich place, its poor neighbours."""

from _o1_03 import molecules, page, paint, put, way, words

from chb.figlib import FULL, figure

COLOURS = "real"
METHANOL = molecules.structure("structures/methanol.yaml")
CARBON, OXYGEN, PROTON = 1, 2, 6                    # the hydrogens stand after the two atoms of the record: 3, 4, 5 on carbon, 6 on oxygen


@figure("o1-03-map-by-hand", size=(FULL, 1.6), kind="structure",
        alt="Methanol three times with an arrow between the drawings. First the Lewis structure with two lone pairs on oxygen. Then the same with a red "
            "spot and a minus at oxygen. Then the carbon atom has a pale blue spot with a plus and the hydrogen on oxygen a stronger one. The three "
            "hydrogens on carbon stay white.")
def by_hand(c):
    page(c, FULL, 1.6)
    steps = [{}, {OXYGEN: -1}, {OXYGEN: -1, CARBON: 0.45, PROTON: 1}]
    for k, (spots, t) in enumerate(zip(steps, ("the structure", "the greedy atom", "its neighbours"), strict=True)):
        d = put(c, lambda cc, p: molecules.lewis(cc, METHANOL, p), 0.5 + 4.6 * k, 2.4)
        assert len(d.at) == 6
        paint(c, d, spots, away={OXYGEN: 125, CARBON: 135, PROTON: 0})
        words(c, 1.75 + 4.6 * k, 0.4, t, "mutedtext")
        if k:
            way(c, 4.6 * k - 0.75, 2.4, 0.8)
