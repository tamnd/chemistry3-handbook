"""B2, Chapter 7, fig:cit-summary. Five pictures for the five ideas of the chapter."""

from _b2_07 import ACCENT, COA, FULL, LABEL, SMALL, SULFUR, carbon, figure, mol, page, polar, road, say, tray

H = 3.3
X, Y, R = 6.73, 3.9, 1.5


@figure("b2-07-summary-circle", size=(FULL, H), kind="mechanism",
        alt="A ring in the middle and five pictures around it. Handle: an acetyl group on the sulfur of coenzyme A. Join: two carbon atoms and four make six. Trays: three round ones and a square one, all full, and GTP. Label: 1000, 1000, 500, 250. Roads: arrows out, and a dashed arrow in. Each picture has the number of its section.")
def draw(c):
    page(c, FULL, H)
    for k in range(4):
        road(c, X, Y, R, 128 - 90 * k, 52 - 90 * k, ACCENT, 2.6)
    say(c, X, Y + 0.45, "2 in, 2 out,")
    say(c, X, Y, "four pairs of")
    say(c, X, Y - 0.45, "electrons")
    for x, y, w, t in ((0.15, 5.3, 4.5, "handle: 7.1"), (8.8, 5.3, 4.5, "join: 7.2"), (0.15, 2.1, 4.5, "roads: 7.5"), (8.8, 2.1, 4.5, "trays: 7.3"), (4.2, 0.1, 5.06, "label: 7.4")):
        h = 2.95 if y > 5 else 2.95 if y > 2 else 1.75
        if t.startswith("label"):
            y = 0.1
        else:
            y = y if y > 5 else 2.1
        c.rounded_rect(x, y, x + w, y + (h if y > 1 else 1.75), 0.12, color="#D5D9DE", width=0.8, fill="white")
        say(c, x + 0.2, y + (h if y > 1 else 1.75) - 0.32, t, "right", "mutedtext", SMALL)
    # the handle
    d = mol(c, "s-methyl-ethanethioate", 2.4, 6.45, bond=0.75, coa=5)
    p, q = d.atom(2), d.atom(4)
    c.segment(tuple(p + 0.05 * (q - p)), tuple(q - 0.3 * (q - p)), color=SULFUR, width=2.8)
    # the join
    y = 6.5
    for k in range(2):
        carbon(c, 9.3 + 0.4 * k, y, True)
    say(c, 10.15, y, "+")
    for k in range(4):
        carbon(c, 10.6 + 0.38 * k, y)
    say(c, 12.15, y, "= 6")
    say(c, 11.05, 5.7, r"water, and " + COA + "−SH goes", size=SMALL)
    # the trays
    for k in range(4):
        tray(c, 9.5 + 0.85 * k, 3.7, True, k == 3, 0.32, "")
    say(c, 12.75, 3.7, "GTP")
    say(c, 11.05, 2.7, r"no $\mathrm{O_2}$", size=SMALL)
    # the label
    for k in range(4):
        say(c, 6.55 + 0.75 * k, 1.2, f"{k + 1}", size=SMALL)
        say(c, 6.55 + 0.75 * k, 0.78, ("1000", "1000", "500", "250")[k], color=LABEL, size=SMALL)
        say(c, 6.55 + 0.75 * k, 0.38, ("1000", "0", "0", "0")[k], color="#1D4ED8", size=SMALL)
    say(c, 5.95, 0.78, "methyl", "left", LABEL, SMALL)
    say(c, 5.95, 0.38, "carboxyl", "left", "#1D4ED8", SMALL)
    # the roads
    c.circle((2.4, 3.45), 0.55, color=ACCENT, width=2)
    for a in (150, 90, 30):
        p, q = polar(2.4, 3.45, 0.65, a), polar(2.4, 3.45, 1.15, a)
        c.path([p, q], width=1.1, color="#B45309", arrow="->")
    c.path([(0.9, 2.75), polar(2.4, 3.45, 0.68, 205)], color=ACCENT, width=1.8, dash="dashed", arrow="->")
    say(c, 3.3, 2.42, "fill it with four", size=SMALL)
