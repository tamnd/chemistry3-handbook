"""O2, Chapter 3, fig:imi-summary. Two, one or no hydrogen atom on nitrogen, and what acetone gives with each amine."""

from _o2_03 import FULL, IN, card, cross, figure, general, lines, move, page, ring, words

H = 2.75
ACET = {3: (-.5, .866), 2: (0, 0), 1: (-.5, -.866), 5: (1, 0)}


@figure("o2-03-summary-three-nitrogens", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three columns. Left: an amine with two hydrogen atoms on nitrogen, the letters A and L, and the imine with C=N. Middle: an amine with one "
            "hydrogen atom on nitrogen, the letters A, L and H, and the enamine with C=C. Right: an amine with no hydrogen atom on nitrogen, and a "
            "red cross: nothing that lasts.")
def summary(c):
    page(c, FULL, H)
    rows = (("two H on N", "[H:6][N:5]([H:7])[CH3:22]", (6, 7), "AL", "imine"),
            ("one H on N", "[H:6][N:5]([CH3:21])[CH3:22]", (6,), "ALH", "enamine"),
            ("no H on N", "[CH3:20][N:5]([CH3:21])[CH3:22]", (), "", "nothing that lasts"))
    for k, (head, s, hs, word, name) in enumerate(rows):
        x0 = 0.1 + 4.5 * k
        m = x0 + 2.13
        card(c, x0, 0.1, x0 + 4.26, 6.85)
        words(c, m, 6.4, head)
        named = {n: "R" for n in (20, 21, 22) if f":{n}]" in s}
        _, at = general(c, s, m, 5.15, {5: (0, 0), 6: (-.866, .5), 20: (-.866, .5), 7: (-.866, -.5), 21: (-.866, -.5), 22: (1, 0)}, names=named,
                        pairs=(5,), bond=0.8, middle=True)
        for n in hs:
            ring(c, at(n), IN, 0.24, dash="dashed")
        c.arrow((m, 4.25), (m, 3.35), width=1.0)
        for i, w in enumerate(word):
            move(c, w, m + 0.55 + 0.6 * i, 3.8)
        if k == 0:
            general(c, "[CH3:3][C:2]([CH3:1])=[N:5][CH3:22]", m, 1.95, ACET | {22: (1.5, -.866)}, names={22: "R"}, pairs=(5,), bond=0.85, letters=(1, 3),
                    middle=True)
        elif k == 1:
            general(c, "[CH2:3]=[C:2]([CH3:1])[N:5]([CH3:21])[CH3:22]", m, 1.95, ACET | {21: (1.5, .866), 22: (1.5, -.866)}, names={21: "R", 22: "R"},
                    pairs=(5,), bond=0.85, letters=(1, 3), middle=True)
        else:
            cross(c, m, 2.35, 0.35)
            lines(c, m, 1.45, ("the amine", "goes back"), "muted")
        words(c, m, 0.5, name, "accent" if k < 2 else "ink")
