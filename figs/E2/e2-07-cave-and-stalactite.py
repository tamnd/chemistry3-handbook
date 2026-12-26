"""E2, Chapter 7: stone is dissolved under the soil and set down again in the cave."""

from _e2_07 import BACK, BLUE, FILL, FINE, FULL, GREY, INK, LIFE, SOIL, STONE, WATER, drop, figure, gas, mix, page, plant, tint, words

H = 3.25


@figure("e2-07-cave-and-stalactite", size=(FULL, H), kind="drawing",
        alt="A hill cut open. On top grass and brown soil with carbon dioxide molecules in it, marked 2 percent. Under it pale limestone with a crack, through which water goes down. The crack ends at the roof of a cave, where a stalactite hangs with a drop at its tip. Under it stands a stalagmite. In the cave there are few carbon dioxide molecules, marked 0.2 percent, and an arrow shows the gas leaving the drop. At the right stand the two amounts of dissolved stone, 176 and 82 milligrams in a litre.")
def draw(c):
    page(c, FULL, H)
    X = 8.7                                   # the right edge of the hill
    c.polygon([(0.1, 0.15), (X, 0.15), (X, 5.6), (0.1, 5.6)], fill=STONE, color=None, layer=BACK)
    c.polygon([(0.1, 5.6), (X, 5.6), (X, 6.75), (0.1, 6.75)], fill=tint(SOIL, 0.55), color=None, layer=BACK)
    c.segment((0.1, 6.75), (X, 6.75), color=SOIL, width=1.4)
    for y in (4.9, 1.0):
        c.segment((0.1, y), (X, y), color=mix(SOIL, 0.65), width=0.6, layer=BACK)
    for k in range(26):
        x = 0.25 + 0.33 * k
        c.segment((x, 6.75), (x - 0.06, 7.0), color=LIFE, width=1.0)
        c.segment((x, 6.75), (x + 0.07, 7.05), color=LIFE, width=1.0)
    for x, d in ((1.6, -1), (6.9, 1)):
        plant(c, x, 6.8, 0.5)
        c.path([(x, 6.75), (x + 0.12 * d, 6.3), (x + 0.35 * d, 5.85)], color=LIFE, width=1.0)
        c.path([(x, 6.75), (x - 0.15 * d, 6.35), (x - 0.2 * d, 5.95)], color=LIFE, width=1.0)
    for x, y, a in ((0.75, 6.2, 20), (2.75, 6.35, -30), (3.45, 5.95, 60), (4.9, 6.35, 10), (5.6, 5.95, -50), (7.7, 6.35, 35), (8.2, 5.9, -10), (2.3, 5.85, 5)):
        gas(c, x, y, r=0.12, turn=a)
    hollow = [(0.9, 0.75), (0.7, 2.0), (1.4, 3.2), (3.0, 3.75), (4.3, 3.85), (5.8, 3.75), (7.2, 3.3), (8.0, 2.2), (7.8, 0.8), (6.0, 0.6), (3.0, 0.6), (1.5, 0.6), (0.9, 0.75)]
    c.path(hollow, smooth=True, fill="white", color=mix(SOIL, 0.3), width=1.2, layer=FILL)
    c.path([(4.05, 5.6), (4.2, 5.0), (4.1, 4.5), (4.32, 3.95)], color=BLUE, width=3.2)
    c.path([(4.05, 6.6), (4.05, 5.6)], color=BLUE, width=2.0, dash="dashed")
    c.polygon([(3.92, 3.92), (4.72, 3.92), (4.45, 2.95), (4.36, 2.4), (4.28, 2.4), (4.19, 2.95)], fill="#F5EFDF", color=INK, width=1.0)
    c.polygon([(3.75, 0.55), (4.95, 0.55), (4.6, 1.05), (4.42, 1.3), (4.22, 1.3), (4.05, 1.05)], fill="#F5EFDF", color=INK, width=1.0)
    drop(c, 4.32, 2.17, 0.11)
    gas(c, 5.4, 2.35, r=0.12, turn=15)
    c.arrow((4.55, 2.2), (5.05, 2.29), color=GREY, width=1.3)
    words(c, 5.76, 2.4, "CO₂ goes out", GREY, pos="right", size=FINE)
    words(c, 2.35, 1.65, "a stone grows", size=FINE)
    words(c, 2.35, 1.25, "here and here", size=FINE)
    c.segment((3.35, 1.8), (4.12, 2.85), color="muted", width=0.6)
    c.segment((3.35, 1.2), (3.85, 0.95), color="muted", width=0.6)
    words(c, 9.0, 6.3, "air in the soil:", pos="right")
    words(c, 9.0, 5.85, "2 percent CO₂", pos="right")
    words(c, 9.0, 4.95, "The water dissolves", WATER, pos="right")
    words(c, 9.0, 4.5, "176 mg of stone in a litre.", WATER, pos="right")
    words(c, 9.0, 2.8, "air in the cave:", pos="right")
    words(c, 9.0, 2.35, "0.2 percent CO₂", pos="right")
    words(c, 9.0, 1.45, "Only 82 mg can stay.", WATER, pos="right")
    words(c, 9.0, 1.0, "The rest is set down.", WATER, pos="right")
    c.arrow((10.9, 4.1), (10.9, 3.25), color=WATER, width=1.8)
