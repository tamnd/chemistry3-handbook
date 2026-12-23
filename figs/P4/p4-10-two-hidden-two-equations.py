"""P4, Chapter 10, fig:whl-pipes. The balance of the hidden atoms as two baths, each with a tap and a drain."""

from _p4_10 import BACK, FORWARD, FULL, GREY, HIDDEN, UNDER, page, tint, way

from chb.figlib import figure

X0, X1 = 5.1, 8.35


def bath(c, y, level, name, mid):
    c.path([(X0, y + 1.7), (X0, y), (X1, y), (X1, y + 1.7)], width=1.4)
    c.polygon([(X0, y), (X1, y), (X1, y + level), (X0, y + level)], fill=tint(HIDDEN, 0.8), color=None, layer=UNDER)
    c.segment((X0, y + level), (X1, y + level), color=HIDDEN, width=0.8)
    c.label((6.72, y + mid), name, pos="center", color=HIDDEN)


@figure("p4-10-two-hidden-two-equations", size=(FULL, 3.05), kind="drawing",
        alt="Two baths. The upper one holds the hydrogen atoms: step 2 brings them, steps 3 and minus 2 take them away. The lower one holds the "
            "bromine atoms: the start brings two at a time and the end takes two at a time. Beside the lower bath a loop: the turn takes one "
            "bromine atom out and puts one back.")
def baths(c):
    page(c, FULL, 3.05)
    c.text((0.1, 7.35), "what makes them", pos="right", gap=0, color="muted")
    c.text((13.35, 7.35), "what uses them up", pos="left", gap=0, color="muted")
    y = 4.75
    bath(c, y, 0.75, "[\\mathrm{H}]", 0.38)
    way(c, (3.4, y + 1.95), (5.7, y + 1.95), (5.7, y + 0.95), color=FORWARD, width=1.8)
    c.label((3.3, y + 1.95), "\\text{step 2}\\quad k_2[\\mathrm{Br}][\\mathrm{H_2}]", pos="left", gap=1, color=FORWARD)
    for dy, colour, words in ((0.95, FORWARD, "\\text{step 3}\\quad k_3[\\mathrm{H}][\\mathrm{Br_2}]"),
                              (0.2, BACK, "\\text{step }{-2}\\quad k_{-2}[\\mathrm{H}][\\mathrm{HBr}]")):
        way(c, (X1 + 0.05, y + dy * 0.7 + 0.05), (X1 + 0.85, y + dy * 0.7 + 0.05), color=colour, width=1.8)
        c.label((X1 + 0.95, y + dy * 0.7 + 0.05 + (0.1 if dy > 0.5 else -0.05)), words, pos="right", gap=1, color=colour)
    y = 0.75
    bath(c, y, 1.15, "[\\mathrm{Br}]", 0.55)
    way(c, (3.4, y + 1.95), (5.7, y + 1.95), (5.7, y + 1.35), color=HIDDEN, width=1.8)
    c.label((3.3, y + 1.95), "\\text{start}\\quad 2k_1[\\mathrm{Br_2}][\\mathrm{M}]", pos="left", gap=1, color=HIDDEN)
    way(c, (X1 + 0.05, y + 0.5), (X1 + 0.85, y + 0.5), color=GREY, width=1.8)
    c.label((X1 + 0.95, y + 0.5), "\\text{end}\\quad 2k_{-1}[\\mathrm{Br}]^2[\\mathrm{M}]", pos="right", gap=1, color=GREY)
    way(c, (X0 - 0.05, y + 0.85), (3.9, y + 0.85), (3.9, y + 0.3), (X0 - 0.05, y + 0.3), color=FORWARD, width=1.3)
    c.text((3.75, y + 0.77), "the turn takes one", pos="left", gap=0, color=FORWARD)
    c.text((3.75, y + 0.35), "and puts one back", pos="left", gap=0, color=FORWARD)
