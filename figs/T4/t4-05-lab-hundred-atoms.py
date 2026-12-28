"""T4, Chapter 5: the sheet with six fields for the paper lab"""

from _t4_05 import crowd, figure, FULL, GONE, GREY, harvest, NITROGEN, page, panel, plate, RIGHT, says, tint, words

H = 3.3


@figure("t4-05-lab-hundred-atoms", size=(FULL, H), kind="drawing",
        alt="A sheet with six fields: given, harvest, kitchen door, plate, animal and left the way. After the first step 45 dots lie in the harvest and 55 have left the way.")
def f(c):
    page(c, FULL, H)
    spots = (("1  given", 0.3, 4.55), ("2  harvest", 4.75, 4.55), ("3  kitchen door", 9.2, 4.55), ("6  left the way", 0.3, 0.9), ("5  animal", 4.75, 0.9), ("4  plate", 9.2, 0.9))
    for name, x, y in spots:
        panel(c, x, y, x + 4.15, y + 3.3, GONE if name[0] == "6" else RIGHT if name[0] == "4" else GREY)
        words(c, x + 0.2, y + 2.95, name, pos="right")
    crowd(c, 5.2, 4.85, 45, [(45, NITROGEN)], across=10, step=0.36, r=0.12)
    crowd(c, 0.6, 1.1, 55, [(55, GONE)], across=11, step=0.33, r=0.11)
    c.path([(0.75, 4.95), (0.75, 7.0), (4.1, 7.0), (4.1, 4.95)], closed=True, color=tint(GREY, 0.5), width=0.8, dash="dashed")
    words(c, 2.4, 6.0, ["here lay a hundred", "before the first step"], colour="mutedtext")
    says(c, 13.4, 0.4, "drawn after the first step")
