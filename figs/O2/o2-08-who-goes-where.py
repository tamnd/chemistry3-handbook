"""O2, Chapter 8, fig:mic-who-goes-where. Eight partners and their usual door."""

from _o2_08 import FAR, FULL, NEAR, door, figure, general, go, page, panel, say, tint

H = 3.0
S = 0.866
XY = {4: (-S, 1.0 - 0.5), 1: (0, 0), 9: (0, -1), 2: (S, 0.5), 3: (2 * S, 0)}


@figure("o2-08-who-goes-where", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="In the middle an enone with an orange ring round the C=O carbon and a blue dashed ring round the beta carbon. Left, below the word near, two orange cards: R-Li, nearly always, and R-Mg-X, often. Right, below the word far, five blue cards: R2Cu minus, RS minus, R-NH2, the enolate of a 1,3-diester, and water in a cell. "
            "Below the enone a grey card with arrows to both sides: hydride, either way.")
def where(c):
    page(c, FULL, H)
    panel(c, 0.05, 0.05, 4.1, 7.57)
    panel(c, 9.0, 0.05, 13.41, 7.57)
    say(c, 2.08, 7.2, r"\textbf{near}: the C=O carbon", NEAR)
    say(c, 11.2, 7.2, r"\textbf{far}: the beta carbon", FAR)
    for y, what, words in ((5.55, r"$\mathrm{R{-}Li}$", "nearly always"), (3.35, r"$\mathrm{R{-}Mg{-}X}$", "often")):
        card(c, 0.35, y - 0.75, 3.8, y + 0.75, NEAR)
        say(c, 2.08, y + 0.27, what)
        say(c, 2.08, y - 0.3, words, "mutedtext")
    for k, (what, words) in enumerate(((r"$\mathrm{R_2Cu^{-}}$", "a copper reagent"), (r"$\mathrm{RS^{-}}$", "a thiolate"), (r"$\mathrm{R{-}NH_2}$", "an amine"),
                                       (r"$\mathrm{(EtO_2C)_2CH^{-}}$", "a diester enolate"), (r"$\mathrm{H_2O}$", "in a cell, by an enzyme"))):
        y = 6.2 - 1.29 * k
        card(c, 9.25, y - 0.57, 13.2, y + 0.57, FAR)
        say(c, 11.22, y + 0.23, what)
        say(c, 11.22, y - 0.24, words, "mutedtext")
    _, at = general(c, "[O:4]=[C:1]([CH3:9])[CH:2]=[CH2:3]", 6.1, 4.9, xy=XY, bond=1.05, anchor=1, names={9: "R"})
    door(c, at(1), "near", words="", r=0.27)
    door(c, at(3), "far", words="", r=0.27)
    go(c, (4.25, 4.35), (at(1)[0] - 0.42, at(1)[1] - 0.14), NEAR, 1.8)
    go(c, (8.9, 4.35), (at(3)[0] + 0.3, at(3)[1] - 0.25), FAR, 1.8, "dashed")
    card(c, 4.65, 1.0, 8.45, 2.5, "#6B7280")
    say(c, 6.55, 2.05, r"$\mathrm{H^{-}}$")
    say(c, 6.55, 1.45, "hydride: either way", "mutedtext")
    go(c, (5.4, 2.6), (at(1)[0] - 0.17, at(1)[1] - 0.4), "#6B7280", 1.0)
    go(c, (7.55, 2.6), (at(3)[0], at(3)[1] - 0.4), "#6B7280", 1.0)


def card(c, x0, y0, x1, y1, colour):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=0.9, fill=tint(colour, 0.92))
