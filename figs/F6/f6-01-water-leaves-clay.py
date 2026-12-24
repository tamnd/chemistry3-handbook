"""F6, Chapter 1, fig:fcm-water-leaves. Layers of clay in the sun and in the fire."""

from _f6_01 import CLAY, FIRE, FULL, GREY, SOURCE, figure, page, say, tint

from chb.figlib import particles

X0, X1, X2 = 0.3, 5.0, 8.4


def sheet(c, x, y, w=4.1, oh=True):
    c.rounded_rect(x, y - 0.17, x + w, y + 0.17, 0.05, color=CLAY, width=0.9, fill=tint(CLAY, 0.6))
    if oh:
        for k in range(5):
            say(c, x + 0.5 + k * 0.78, y, "OH", size="scriptsize")


@figure("f6-01-water-leaves-clay", size=(FULL, 3.4), aspect="auto", kind="particles",
        alt="Upper row, the sun: three flat crystals of clay with molecules of water between them; an arrow with two heads leads to the same crystals close together. "
            "Lower row, the fire: crystals with OH groups; an arrow with one head leads to crystals that are joined, without OH, and water leaves.")
def leaves(c):
    page(c, FULL, 3.4)
    say(c, 0.1, 8.3, "the sun: water between the flat crystals", pos="right", color=GREY)
    for k in range(3):
        sheet(c, X0, 5.35 + 1.0 * k)
        sheet(c, X2, 5.75 + 0.55 * k)
    for row in range(2):
        for k in range(4):
            particles.molecule(c, (X0 + 0.6 + 0.97 * k + 0.2 * row, 5.85 + row), "H2O", 0.2, turn=40 * k + 25 * row)
    c.path([(4.75, 6.35), (8.05, 6.35)], color=SOURCE, width=1.6, arrow="<->")
    say(c, 6.4, 6.75, "water goes and comes", color=SOURCE)
    c.segment((0.1, 4.55), (13.3, 4.55), color="light", width=0.8)
    say(c, 0.1, 4.15, "the fire: water from the crystals themselves", pos="right", color=GREY)
    for k in range(3):
        sheet(c, X0, 1.15 + 0.75 * k)
        sheet(c, X2, 1.5 + 0.42 * k, oh=False)
    for k in range(5):
        for r in range(2):
            c.segment((X2 + 0.5 + 0.78 * k, 1.67 + 0.42 * r), (X2 + 0.5 + 0.78 * k, 1.75 + 0.42 * r), color=CLAY, width=3.0)
    c.arrow((4.75, 1.9), (8.05, 1.9), color=FIRE, width=1.8)
    say(c, 6.4, 1.45, "only this way", color=FIRE)
    for x, y, t in ((5.4, 2.55, 10), (6.4, 3.0, 60), (7.4, 3.45, 130)):
        particles.molecule(c, (x, y), "H2O", 0.33, turn=t)
    say(c, 10.45, 0.75, "joined, and without OH", color=GREY)
    say(c, 0.1, 0.25, "not to scale", pos="right", color=GREY)
