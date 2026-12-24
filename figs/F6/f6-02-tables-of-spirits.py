"""F6, Chapter 2, fig:alc-tables-of-spirits. The three groups of the Jabir texts (Haq 1990, page 249) with the names of today."""

from _f6_02 import FULL, GREY, SOURCE, TODAY, WATER, WOOD, W, card, ch, figure, page, say

GROUPS = (("spirits", WATER, (("sulfur", ch("S")), ("sal ammoniac", ch("NH4Cl")))),
          ("metals", "#8A6A12", (("gold, silver", ch("Au") + ", " + ch("Ag")), ("copper, iron", ch("Cu") + ", " + ch("Fe")), ("tin, lead", ch("Sn") + ", " + ch("Pb")),
                          ("khar sini", "not known"))),
          ("other bodies", WOOD, (("shells", ch("CaCO3")), ("onyx", ch("SiO2")), ("mica", "a group of minerals"))))
ASK = ("Does it go away as vapour?", "Can it be hammered?")


@figure("f6-02-tables-of-spirits", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two questions sort all substances into three boxes. Does it go away as vapour? Yes: spirits, with sulfur and sal ammoniac. If not: can it be hammered? Yes: metals, with gold, silver, copper, iron, "
            "tin, lead and khar sini, which has no name of today. No: other bodies, with shells, onyx and mica. Mercury stands between the spirits and the metals.")
def groups(c):
    page(c, FULL, 3.0)
    card(c, 0.1, 6.5, 5.1, 7.3, GREY, 0.96)
    say(c, 2.6, 6.9, ASK[0])
    card(c, 6.4, 6.5, 10.4, 7.3, GREY, 0.96)
    say(c, 8.4, 6.9, ASK[1])
    boxes = ((0.1, 3.8), (4.85, 8.95), (9.4, W - 0.05))
    c.segment((5.1, 6.9), (6.38, 6.9), color=GREY, width=1.0, arrow="->")
    say(c, 5.72, 7.15, "no", color=GREY)
    for x, y0, words, side in ((1.95, 6.5, "yes", 0.35), (7.4, 6.5, "yes", 0.35), (9.9, 6.5, "no", 0.3)):
        c.segment((x, y0), (x, 5.75), color=GREY, width=1.0, arrow="->")
        say(c, x + side, 6.12, words, color=GREY)
    for (x0, x1), (name, colour, rows) in zip(boxes, GROUPS, strict=True):
        card(c, x0, 1.55, x1, 5.7, colour, 0.92, 1.1)
        say(c, (x0 + x1) / 2, 5.3, r"\textbf{" + name + "}", color=colour)
        for k, (old, new) in enumerate(rows):
            say(c, x0 + 0.15, 4.5 - 0.75 * k, old, pos="right", color=SOURCE)
            say(c, x1 - 0.15, 4.5 - 0.75 * k, new, pos="left", color=TODAY, size="footnotesize" if "group" not in new else "scriptsize")
    c.path([(2.6, 1.2), (6.1, 1.2)], color=GREY, width=1.0, arrow="<->")
    for x in (2.6, 6.1):
        c.segment((x, 1.2), (x, 1.5), color=GREY, width=1.0)
    card(c, 3.15, 0.85, 5.55, 1.5, GREY, 0.85)
    say(c, 4.35, 1.17, r"mercury, " + ch("Hg"))
    say(c, 0.1, 0.35, "blue: the name in the text", pos="right", color=SOURCE)
    say(c, 5.6, 0.35, "green: the name of today", pos="right", color=TODAY)
    say(c, 6.35, 1.17, "it shines, and it goes away in the fire", pos="right", color=GREY)
