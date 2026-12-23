"""O2, Chapter 3, fig:imi-two-sides. The E form and the Z form of the imine from ethanal and propan-1-amine."""

from _o2_03 import FULL, IN, card, figure, general, page, words

H = 1.9
S = "[CH3:1][C:2]([H:4])=[N:5][CH2:22][CH2:21][CH3:20]"


@figure("o2-03-imine-has-two-sides", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two drawings of the imine of ethanal and propan-1-amine, with the lone pair on nitrogen. Left, E: the CH3 group is above the double bond "
            "and the chain on nitrogen is below it. Right, Z: the CH3 group and the chain are both above the double bond.")
def two_sides(c):
    page(c, FULL, H)
    for x, up, name, t in ((0.1, -1, "E", "the chains on different sides"), (6.9, 1, "Z", "both chains on one side")):
        card(c, x, 0.1, x + 6.46, 4.7)
        xy = {1: (-.5, .866), 2: (0, 0), 4: (-.5, -.866), 5: (1, 0), 22: (1.5, up * .866), 21: (2.5, up * .866), 20: (3.0, up * 1.732)}
        if up > 0:
            xy |= {20: (3.0, 0)}
        general(c, S, x + 3.6, 2.6, xy, pairs=(5,), bond=0.95, letters=(1,), middle=True)
        words(c, x + 0.45, 4.3, f"$\\mathit{{{name}}}$", size="large")
        words(c, x + 3.23, 0.45, t)
    assert IN
