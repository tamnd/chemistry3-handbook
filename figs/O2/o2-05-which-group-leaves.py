"""O2, Chapter 5, fig:acy-which-group-leaves. Three middles with the numbers of the groups that could go."""

from _o2_05 import CROSS, IN, OUT, PKA, general, mark, page, panel, ring, words

from chb.figlib import FULL, figure

H = 2.35
ETHANOL, WATER, AMMONIA = PKA["ethanol"][0], PKA["water"][0], PKA["ammonia N-H"][0]
ACID_OF_CHLORIDE = -7                                       # the table of O1, a rounded value

ROWS = (("ester and hydroxide", "[OH:6]", WATER, "14.00", "[O:4][CH2:5][CH3:7]", ETHANOL, "15.9"),
        ("ester and ammonia", "[NH2:6]", AMMONIA, "35", "[O:4][CH2:5][CH3:7]", ETHANOL, "15.9"),
        ("ester and chloride", "[Cl:6]", ACID_OF_CHLORIDE, r"$-7$", "[O:4][CH2:5][CH3:7]", ETHANOL, "15.9"))


@figure("o2-05-which-group-leaves", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three middles, each a carbon atom with four single bonds to CH3, to an oxygen atom with a minus sign, to OCH2CH3 and to the new partner. A number stands beside "
            "each group, the pKa of its acid. First: OH 14.00 and OCH2CH3 15.9. Second: NH2 35 and OCH2CH3 15.9. Third: Cl minus 7 and OCH2CH3 15.9. The "
            "CH3 group has the number near 60 each time. A ring marks the group with the lowest number: OH, OCH2CH3 and Cl.")
def groups(c):
    page(c, FULL, H)
    places = CROSS | {5: (1.5, 0.866), 7: (2.5, 0.866)}
    for k, (title, new, a, ta, tail, b, tb) in enumerate(ROWS):
        x0 = 0.05 + 4.46 * k
        panel(c, x0, 0.75, x0 + 4.38, 5.2)
        words(c, x0 + 2.19, 5.6, title)
        d, at = general(c, "[CH3:1][C:2]([O-:3])(" + new + ")" + tail, places, x0 + 1.75, 3.1, None, {6: IN, 4: OUT}, letters=(1,), anchor=2, bond=0.85)
        p = at(6 if a < b else 4)
        ring(c, (p[0] + (0.1 if tail and new == "[OH:6]" else 0), p[1]), "accent", 0.31, 1.3)
        mark(c, at(6), IN, 0.24)
        mark(c, at(4), OUT, 0.24)
        words(c, at(6)[0] + 0.66, at(6)[1] - 0.12, ta, IN, "right")
        words(c, at(4)[0] + 0.1, at(4)[1] - 0.52, tb, OUT, "right")
        words(c, x0 + 0.62, 2.45, "near 60", "muted")
    words(c, 6.73, 0.35, "ring: the group with the lowest number leaves most easily", "accent")
