"""O2, Chapter 7, fig:ald-water-leaves. The aldol of ethanal loses water in base: the moves H and L*."""

from _o2_07 import FULL, GIVE, TAKE, fields, figure, move, page, piece, say, scene, step

H = 1.95
M = step("aldol-loses-water-in-base")
WORDS = ["the base takes a proton", "hydroxide leaves at beta", "C=C beside C=O"]


@figure("o2-07-water-leaves-in-base", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three fields. First hydroxide takes a proton from the alpha carbon of 3-hydroxybutanal, and an enolate forms. Then the pair of the enolate makes a double bond between alpha and beta, and the OH group leaves the beta carbon as hydroxide. "
            "Last but-2-enal with C=C beside C=O, and a hydroxide ion. The Greek letters alpha and beta mark the two carbon atoms.")
def water(c):
    page(c, FULL, H)
    for k, b in enumerate(fields(c, 2.54 * H, 1, 3)):
        scene(c, b, k + 1, WORDS[k])
        _, at = piece(c, M, k + 1, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + 0.2, shade=[(GIVE, 4, 5), (TAKE, 8, 9)], bond=0.86, letters=(5,))
        p, q = at(4), at(9)
        say(c, p[0] - (0.32 if k == 0 else 0), p[1] - (0.33 if k == 0 else 0.42), r"$\alpha$", GIVE)
        say(c, q[0], q[1] - 0.42, r"$\beta$", TAKE)
        if k < 2:
            move(c, ("H", "L*")[k], b[2] - 0.55, b[3] - 0.45)
