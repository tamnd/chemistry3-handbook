"""O2, Chapter 8, fig:mic-summary. Both doors of an enone, their guests, the two valleys and the words."""

from _o2_08 import FAR, FULL, NEAR, door, five, figure, general, go, page, panel, say, smooth, word

H = 3.3
S = 0.866
XY = {4: (-S, 0.5), 1: (0, 0), 9: (0, -1), 2: (S, 0.5), 3: (2 * S, 0)}


@figure("o2-08-summary-near-and-far", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Above, an enone with an orange ring at the C=O carbon and a blue dashed ring at the beta carbon. From the left R-Li and R-Mg-X come to the near door; from the right RS minus, R-NH2, R2Cu minus and a diester enolate come to the far door. "
            "Below left, two hills: a low one to the near product and a high one to the deeper valley of the far product. Below right, a product with the numbers 1 to 5 from C=O to C=O and the word H, E.")
def both(c):
    page(c, FULL, H)
    panel(c, 0.05, 4.25, 13.41, 8.33)
    panel(c, 0.05, 0.05, 6.9, 4.1)
    panel(c, 7.05, 0.05, 13.41, 4.1)
    _, at = general(c, "[O:4]=[C:1]([CH3:9])[CH:2]=[CH2:3]", 5.9, 6.6, xy=XY, bond=1.05, anchor=1, names={9: "R"})
    door(c, at(1), "near", words="", r=0.27)
    door(c, at(3), "far", words="", r=0.27)
    for x, side, title, rows, colour in ((0.35, "right", r"\textbf{near}: first", (r"$\mathrm{R{-}Li}$", r"$\mathrm{R{-}Mg{-}X}$"), NEAR),
                                         (13.1, "left", r"\textbf{far}: in the end", (r"$\mathrm{RS^{-}}$, $\mathrm{R{-}NH_2}$", r"$\mathrm{R_2Cu^{-}}$", "a diester enolate"), FAR)):
        say(c, x, 7.9, title, colour, side)
        for k, t in enumerate(rows):
            say(c, x, 7.2 - 0.6 * k, t, "ink", side)
    go(c, (2.7, 6.3), (at(1)[0] - 0.42, at(1)[1] - 0.12), NEAR, 1.8)
    go(c, (10.0, 6.1), (at(3)[0] + 0.42, at(3)[1] - 0.12), FAR, 1.8, "dashed")
    say(c, 5.9, 4.7, "who can fall off again ends at the far door", "mutedtext")
    m, n, f = 2.55, 1.75, 0.85
    c.path([(0.8, n), *reversed(smooth([(3.35, m), (2.35, 3.2), (1.3, n)]))], color=NEAR, width=2.0)
    c.path([*smooth([(3.35, m), (4.45, 3.75), (5.6, f)]), (6.2, f)], color=FAR, width=2.0, dash="dashed")
    c.circle((3.35, m), 0.08, fill="ink", color=None)
    say(c, 1.2, n - 0.35, "near product", NEAR)
    say(c, 5.65, f - 0.38, "far product", FAR)
    say(c, 3.35, m - 0.35, "start", "mutedtext")
    five(c, "dione", 10.2, 2.35, 0.76)
    word(c, ["H", "E"], 7.45, 3.65, 0.22)
    say(c, 12.95, 0.42, "1,5: a Michael addition", "mutedtext", "left")
