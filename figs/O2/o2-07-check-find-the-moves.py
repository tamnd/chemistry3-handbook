"""O2, Chapter 7, fig:ald-check-moves. Three steps from living cells, without arrows and colours, for a check."""

from _o2_07 import FULL, chain, figure, general, page, panel, say, tag

H = 3.55


@figure("o2-07-check-find-the-moves", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rows. A: an enamine with N-Lys and the aldehyde T-CHO give an iminium ion with a new C-C bond, an OH group on each side of it. B: a malonyl thioester with a COO minus group and a chain on S-Enz give a 3-oxo thioester, carbon dioxide and Enz-S minus. C: fructose 1,6-bisphosphate gives an aldehyde and a ketone, each with one phosphate group.")
def moves(c):
    page(c, FULL, H)
    high = (2.54 * H - 0.1) / 3
    mid = [0.05 + high * (2.5 - k) for k in range(3)]
    for k, y in enumerate(mid):
        panel(c, 0.05, y - high / 2 + 0.05, 13.41, y + high / 2 - 0.05)
        tag(c, "ABC"[k], 0.42, y + high / 2 - 0.42)
    s = 0.866
    y = mid[0] - 0.05
    xy = {5: (0, 0), 7: (0, -1), 3: (s, 0.5), 1: (s, 1.5), 2: (2 * s, 2.0), 4: (2 * s, 0)}
    general(c, "[CH3:4][C:3]([NH:1][CH3:2])=[CH:5][OH:7]", 2.4, y, xy=xy, names={4: "R", 2: "Lys"}, bond=0.68, middle=True)
    say(c, 4.1, y, "+")
    chain(c, "T C(=O)", 5.35, y, 0.68)
    arrow(c, 6.75, y)
    xy = {5: (0, 0), 7: (0, -1), 3: (s, 0.5), 1: (s, 1.5), 2: (2 * s, 2.0), 4: (2 * s, 0), 10: (-s, 0.5), 11: (-s, 1.5), 12: (-2 * s, 0)}
    general(c, "[CH3:4][C:3](=[NH+:1][CH3:2])[CH:5]([OH:7])[CH:10]([OH:11])[CH3:12]", 10.0, y, xy=xy, names={4: "R", 2: "Lys", 12: "T"}, bond=0.68, middle=True)
    y = mid[1]
    malonyl(c, 2.5, y)
    say(c, 4.22, y, "+")
    chain(c, "chain C(=O) S Enz", 5.6, y, 0.62)
    arrow(c, 7.4, y)
    chain(c, "chain C(=O) C C(=O) S R", 9.75, y, 0.62)
    say(c, 12.6, y + 0.35, r"$+\ \mathrm{CO_2}$")
    say(c, 12.6, y - 0.3, r"$+\ \mathrm{Enz{-}S^-}$")
    y = mid[2]
    chain(c, "P O C C(O) C(O) C(O) C(=O) C O P", 3.75, y, 0.62)
    arrow(c, 7.2, y)
    chain(c, "P O C C(O) C(=O)", 9.0, y, 0.6)
    say(c, 10.65, y, "+")
    chain(c, "C(O) C(=O) C O P", 12.0, y, 0.6)


def malonyl(c, x, y):
    s = 0.866
    xy = {1: (-3 * s, -0.5), 2: (-2 * s, 0), 3: (-2 * s, 1), 4: (-s, -0.5), 5: (0, 0), 6: (0, 1), 7: (s, -0.5), 8: (2 * s, 0)}
    general(c, "[O-:1][C:2](=[O:3])[CH2:4][C:5](=[O:6])[S:7][CH3:8]", x, y, xy=xy, names={8: "R"}, bond=0.62, middle=True)


def arrow(c, x, y):
    c.path([(x - 0.35, y), (x + 0.35, y)], color="ink", width=1.0, arrow="->")
