"""Q2, Chapter 11, fig:chg-levels. The four outer filled orbitals of water as the program gives them, real HF/STO-3G functions."""

from _q2_11 import FULL, GREY, SMALL, level, lobes, look, orbital, page, words

from chb.figlib import figure


@figure("q2-11-levels-of-water", size=(FULL, 2.05), kind="orbital",
        alt="Four pictures of water in a row, from the lowest to the highest level. The first has one blue lobe over the whole molecule. The second has a blue and "
            "an orange lobe side by side, one on each bond. The third has a large lobe away from the hydrogen atoms and one of the other colour between them. The "
            "fourth has two equal lobes in front of the molecule and behind it. Their energies are minus 34.4, minus 16.6, minus 12.3 and minus 10.6 eV.")
def fig(c):
    page(c, FULL, 2.05)
    view = look(38, 22, ((0, 1, 0), (0, 0, -1), (-1, 0, 0)))
    for i, x in zip((2, 3, 4, 5), (1.75, 5.1, 8.4, 11.75)):
        k = orbital("levels", i)
        lobes(c, k * (1 if k[1] + k[2] + k[3] + k[4] > 0 else -1), (x, 3.0), 0.92, view)
        words(c, x, 0.75, rf"$-{-level(i):.1f}$ eV")
    words(c, 6.73, 0.2, "from the lowest to the highest", size=SMALL, color=GREY)
    assert [round(level(i), 1) for i in (2, 3, 4, 5)] == [-34.4, -16.6, -12.3, -10.6]
