"""O1, Chapter 14, fig:map-one-card. One card of the milestone with its answer in three strips. The moving figure card-shuffler
has all twenty cards in a mixed order."""

from _o1_14 import INKS, cards, mol, page, words

from chb.figlib import FULL, figure

H = 2.45


@figure("o1-14-card-shuffler", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Card 3 with three strips under it. The card: 2-bromo-2-methylpropane and water, an arrow and a question mark. Strip "
            "one, which gate decides: 3, charges. Strip two, what comes out: 2-methylpropan-2-ol and 2-methylpropene, much and a "
            "little. Strip three, why: the carbon atom is shut from behind, so bromide leaves first; the cation is caught by "
            "water or loses a proton.")
def card_shuffler(c):
    page(c, FULL, H)
    cards(c, 3, [(["2-bromo-2-methylpropane"], "water", "")], top=6.15, high=1.8)
    for (low, high), word in zip(((3.55, 4.3), (1.6, 3.4), (0.1, 1.45)), ("Which gate?", "What comes out?", "Why?"), strict=True):
        c.rounded_rect(0.1, low, 13.35, high, 0.12, color="light", width=0.8)
        words(c, 0.35, (low + high) / 2, word, "mutedtext", "right")
    words(c, 3.6, 3.92, "3, charges", INKS[2], "right")
    x = mol(c, "2-methylpropan-2-ol", 3.6, 2.5, 0.66).box[2] + 0.6
    x = mol(c, "2-methylpropene", x, 2.5, 0.66).box[2] + 0.6
    words(c, x, 2.5, "much and a little", "ink", "right")
    words(c, 3.6, 0.99, "The carbon atom is shut from behind, so bromide leaves first.", "ink", "right")
    words(c, 3.6, 0.56, "The cation is caught by water or loses a proton.", "ink", "right")
