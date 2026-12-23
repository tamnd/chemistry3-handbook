"""O1, Chapter 13, fig:oxy-hand. The two ways of Phillips (1923) from one alcohol to one ether, with the hand kept and turned."""

from _o1_13 import HAND, TURNED, arrow, lines, molecules, page, record, shape, words

from chb.figlib import FULL, figure

H = 3.3
UP, DOWN = 23.50, -19.90                 # degrees, 5461 angstroms, 1 dm (Phillips 1923)
assert 0.8 < abs(DOWN) / UP < 0.9


@figure("o1-13-hand-kept-hand-turned", size=(FULL, H), aspect="auto", kind="structure",
        alt="On the left is (S)-1-phenylpropan-2-ol. The upper way: the proton is taken away, and the oxygen atom comes to ethyl bromide. The ether has the hand S, and it "
            "turns light by plus 23.5 degrees. The lower way: the sulfonate is made, still S, and ethanol comes from behind. The ether has the hand R and turns "
            "light by minus 19.9 degrees.")
def hand(c):
    page(c, FULL, H)
    b = 0.55
    shape(c, "1-phenylpropan-2-ol-s", 1.55, 4.2, bond=b, highlight=(2, 3))
    words(c, 1.55, 5.35, r"(\textit{S})", HAND)
    arrow(c, (2.75, 4.9), (3.75, 5.9))
    arrow(c, (2.75, 3.5), (3.55, 2.75))
    shape(c, "1-phenylpropan-2-olate-s", 5.35, 6.45, bond=b, highlight=(2, 3))
    shape(c, "1-phenylpropan-2-yl-tosylate-s", 5.4, 2.15, bond=0.46, highlight=(2, 3))
    for y, said, name, ink, angle, s, h in ((6.45, r"$\mathrm{CH_3CH_2Br}$", "2-ethoxy-1-phenylpropane-s", HAND, "+23.5", r"(\textit{S})", (2, 3)),
                                            (2.15, r"$\mathrm{CH_3CH_2OH}$", "2-ethoxy-1-phenylpropane-r", TURNED, "-19.9", r"(\textit{R})", ())):
        arrow(c, (7.5, y), (9.1, y))
        words(c, 8.3, y + 0.35, said)
        shape(c, name, 10.65, y, bond=b, highlight=h)
        words(c, 10.65, y - 1.35, s, ink)
        words(c, 12.8, y, r"$%s^\circ$" % angle, ink)
    words(c, 8.12, 5.95, "the bond C$-$O stays", HAND)
    lines(c, 8.3, 1.45, ["the bond C$-$O", "is replaced"], TURNED)
    words(c, 5.35, 5.15, r"(\textit{S})", HAND)
    words(c, 5.35, 0.35, r"(\textit{S})", HAND)
    assert molecules and record
