"""O2, Chapter 8, fig:mic-six-atoms. The new ring: two atoms from the ketone, four from the enone."""

from _o2_08 import FULL, GIVE, TAKE, band, chain, figure, general, math, molecules, page, piece, say, step

H = 1.95
S = math.sqrt(3) / 2


@figure("o2-08-six-atoms-two-colours", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, cyclohexanone with its C=O carbon and one alpha carbon in orange, and but-3-en-2-one with all four carbon atoms in blue. Right of an arrow stand two rings that share a side. In the new ring two atoms are orange and four are blue, and the two bonds between the colours are thick. Water stands below the arrow.")
def six(c):
    page(c, FULL, H)
    xy = {k + 1: (math.sin(math.pi * k / 3), math.cos(math.pi * k / 3)) for k in range(6)} | {7: (0, 2)}
    _, at = general(c, "[C:1]1(=[O:7])[CH2:2][CH2:3][CH2:4][CH2:5][CH2:6]1", 1.5, 2.9, xy=xy, bond=0.8, middle=True)
    band(c, [at(1), at(2)], GIVE, 0.25)
    say(c, 3.0, 2.6, "+")
    chain(c, "C = C C(=O) C", 4.75, 2.9, 0.85, "taker")
    molecules.reaction_arrow(c, (6.75, 2.7), "->", 1.1)
    say(c, 7.3, 2.15, r"$\mathrm{H_2O}$ out", "mutedtext")
    _, at = piece(c, step("ring-act-three-water"), 2, 10.75, 2.9, shade=[(GIVE, 1, 2), (TAKE, 3, 4), (TAKE, 4, 5), (TAKE, 5, 6)], new=[(2, 3)], bond=0.92, only=[0], r=0.25, pairs=())
    c.segment(at(6), at(1), color="ink", width=2.8)
    for x, text in ((1.5, r"$\mathrm{C_6H_{10}O}$"), (4.75, r"$\mathrm{C_4H_6O}$"), (10.75, r"$\mathrm{C_{10}H_{14}O}$")):
        say(c, x, 0.95, text)
    for x, text in ((1.5, "gives two"), (4.75, "gives four"), (10.75, "a ring of six")):
        say(c, x, 0.4, text, "mutedtext")
