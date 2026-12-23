"""O1, Chapter 10, fig:alk-problem-three. Three drawings of the second step with bromine; one is right."""

from _o1_10 import POOR, bent, letters, page, words

from chb.figlib import FULL, figure

H = 2.15
X = (2.25, 6.73, 11.2)


@figure("o1-10-problem-three-additions", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three drawings, each with the ring of two carbon atoms and a bromine atom with a plus sign above. In A the bromide ion stands above, beside the bridge, and its arrow goes down to a carbon "
            "atom. In B the bromide ion stands below, its arrow goes up to a carbon atom, and a second arrow goes from the bond on the other side of that atom to the bridge. In C the "
            "bromide ion stands below, and an arrow goes from the plus sign down to the bromide ion.")
def three(c):
    page(c, FULL, H)
    for k, (x, t) in enumerate(zip(X, "ABC", strict=True)):
        s = letters(c, {1: (-0.8, 0, r"$\mathrm{CH_2}$"), 2: (0.8, 0, r"$\mathrm{CH_2}$"), 3: (0, 1.15, r"$\mathrm{Br}$")}, [(1, 2), (1, 3), (2, 3)], (x, 2.65), 0.95, trim=0.3)
        c.text((x + 0.42, s[3][1] + 0.2), "$+$", color=POOR, gap=0)
        ion = (x + 1.45, 4.65) if k == 0 else (x + 0.76, 1.1)
        c.text(ion, r"$\mathrm{{:}Br^{-}}$", gap=0)
        words(c, x, 0.35, t)
        three_arrows(c, k, x, s, ion)


def three_arrows(c, k, x, s, ion):
    if k == 0:
        bent(c, (ion[0], ion[1] - 0.25), (s[2][0] + 0.3, s[2][1] + 0.25), 0.3)
    elif k == 1:
        bent(c, (ion[0], ion[1] + 0.25), (s[2][0], s[2][1] - 0.27), 0.3)
        bent(c, ((s[2][0] + s[3][0]) / 2, (s[2][1] + s[3][1]) / 2), (s[3][0] + 0.32, s[3][1] - 0.02), -0.35)
    else:
        bent(c, (x + 0.6, s[3][1] + 0.2), (ion[0] + 0.35, ion[1] + 0.2), 0.75)
