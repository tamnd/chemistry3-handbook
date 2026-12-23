"""P4, Chapter 15, fig:clo-derive. The five moves of the derivation, one in each line."""

from _p4_15 import FULL, HIDDEN, HOI, IOD, NEW, PER, card, page, tint

from chb.figlib import figure


@figure("p4-15-derive-the-whole-law",
        size=(FULL, 2.9),
        aspect="auto",
        kind="drawing",
        alt="Five lines with a number, a move and a formula. One, the rates of the three steps. Two, gain equals loss for the "
        "hidden HOI. Three, solve for HOI: k2 times iodide times peroxide over the sum k3 iodide plus k4 peroxide. Four, iodine"
        " comes from one step only: r is k3 times HOI times iodide. Five, put it in: the whole law with the sum below the line.")
def derive_the_whole_law(c):
    page(c, FULL, 2.9)
    i, p, h = "[" + IOD + "]", "[" + PER + "]", "[" + HOI + "]"
    rows = (
        ("write the rates", "k_2" + i + p + "\\quad k_3" + h + i + "\\quad k_4" + h + p),
        ("gain = loss", "k_2" + i + p + " = k_3" + h + i + " + k_4" + h + p),
        ("solve for the hidden one", h + " = \\frac{k_2" + i + p + "}{k_3" + i + " + k_4" + p + "}"),
        ("where is iodine made?", "r = k_3" + h + i),
        ("put it in", "r = \\frac{k_2 k_3" + i + "^2" + p + "}{k_3" + i + " + k_4" + p + "}"),
    )
    for n, (words, tex) in enumerate(rows):
        y = 6.65 - 1.42 * n
        col = HIDDEN if n < 4 else NEW
        if n == 4:
            card(c, 4.9, y - 0.62, 13.3, y + 0.62, NEW, tint(NEW, 0.93))
        c.circle((0.45, y), 0.3, width=0.9, color=col, fill=tint(col, 0.85))
        c.label((0.45, y), str(n + 1), pos="center", color=col)
        c.text((1.0, y), words, pos="right", gap=0)
        c.label((9.1, y), tex, pos="center")
        if n < 4:
            c.path([(0.45, y - 0.42), (0.45, y - 1.0)], color="muted", width=0.8, arrow="->")
