"""T6, Chapter 11, section 3. The circle of a cracker, not to scale."""

# names
from _t6 import LINE, page, says, scatter, words
from _t6_09 import CLAY, same
from _t6_11 import FIRE, GAS, grain

from chb.figlib import FULL, figure
# end

H = 3.1


@figure("t6-11-two-vessels-one-circle", size=(FULL, H), kind="apparatus",
        alt="A circle of grains, not to scale. In a tall pipe on the left oil vapour carries the grains upwards for 2 to 4 seconds and is cracked. At the top the vapour leaves and the grains fall down. They are dark with coke. In the vessel on the right air burns the coke at about 715 degrees Celsius, and the hot clean grains go back to the foot of the pipe. One round takes about 4 minutes.")
def way(c):
    page(c, FULL, H)
    same(55900 / 150, 373, 0)
    same(24 * 60 / 373, 3.9, 1)
    coke = "#1F2937"
    c.segment((3.2, 1.3), (3.2, 6.1), color=LINE, width=2.0)
    c.segment((3.9, 1.7), (3.9, 6.1), color=LINE, width=2.0)
    c.path([(3.2, 6.1), (2.9, 6.3), (2.9, 7.3), (6.0, 7.3), (6.0, 6.3), (5.3, 5.7), (5.3, 5.0)], color=LINE, width=2.0)
    c.path([(3.9, 6.1), (4.4, 6.1), (4.75, 5.7), (4.75, 5.0)], color=LINE, width=2.0)
    for i in range(30):
        s = i / 29
        grain(c, 3.36 + 0.38 * ((i * 7) % 5) / 4, 1.75 + 4.3 * s, 0.07, colour=CLAY if s < 0.35 else "#6B5B4B" if s < 0.7 else coke)
    for i in range(16):
        grain(c, 4.9 + 0.26 * ((i * 3) % 4) / 3, 5.0 + 0.09 * i, 0.07, colour=coke)
    c.path([(5.02, 4.85), (5.02, 4.3), (7.4, 4.3)], color=coke, width=1.8, arrow="->")
    c.path([(7.6, 5.4), (7.6, 2.0), (8.0, 1.6), (9.9, 1.6), (10.3, 2.0), (10.3, 5.4)], color=LINE, width=2.2)
    for i, (x, y) in enumerate(scatter(64, 7.75, 1.8, 10.15, 4.7, 0.11, seed=9)):
        grain(c, x, y, 0.08, colour=coke if y > 3.9 and i % 2 else FIRE)
    c.path([(7.5, 2.1), (4.9, 1.35), (3.95, 1.45)], color=FIRE, width=1.8, arrow="->")
    c.arrow((3.0, 0.75), (3.45, 1.45), color=GAS, width=2.0)
    words(c, 2.9, 0.7, "oil, hot", pos="left", gap=0, colour=GAS)
    c.arrow((8.95, 0.85), (8.95, 1.5), color=GAS, width=2.0)
    words(c, 9.2, 0.95, "air", pos="right", gap=0, colour=GAS)
    c.arrow((5.4, 7.0), (6.9, 7.0), color=GAS, width=2.0)
    words(c, 7.05, 7.0, "vapour, cracked", pos="right", gap=0, colour=GAS)
    c.arrow((8.95, 5.0), (8.95, 5.8), color=GAS, width=2.0)
    words(c, 9.2, 5.75, "burnt gas", pos="right", gap=0, colour=GAS)
    words(c, 1.75, 4.0, ["2 to 4 s", "in the pipe"])
    words(c, 11.95, 3.4, ["coke burns,", "about 715 °C"], colour=FIRE)
    words(c, 6.2, 3.95, "dark grains")
    words(c, 5.95, 2.3, "hot, clean grains", colour=FIRE)
    says(c, 13.35, 0.35, "drawn, not to scale")
