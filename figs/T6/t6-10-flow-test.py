"""T6, Chapter 10, section 5. Two beds with the same time and different speeds."""

# names
from _t6 import LINE, TANK, TUBE, page, rect, says, tint, words
from _t6_10 import part

from chb.figlib import BACK, FULL, figure
# end

H = 2.95


@figure("t6-10-flow-test", size=(FULL, H), kind="apparatus",
        alt="Two beds of grains of the same width. The first is short and one arrow runs through it. The second is twice as long and has two arrows. Under both the time is the same, and only the second one has twice the speed.")
def way(c):
    page(c, FULL, H)
    for k, (y, length, n) in enumerate(((5.35, 3.6, 1), (2.75, 7.2, 2))):
        x = 2.7
        rect(c, x, y - 0.65, x + length, y + 0.65, colour=TUBE, width=2.0, fill=tint(TUBE, 0.92), layer=BACK)
        for i in range(int(length / 0.36)):
            for j in range(3 if i % 2 else 4):
                c.circle((x + 0.2 + 0.36 * i, y + (j - (2 if i % 2 else 3) / 2) * 0.33), 0.145, fill=tint(LINE, 0.5), color=LINE, width=0.6)
        for j in range(n):
            dy = (j - (n - 1) / 2) * 0.5
            c.arrow((x - 1.1, y + dy), (x - 0.08, y + dy), color=TANK, width=1.8)
            c.arrow((x + length + 0.08, y + dy), (x + length + 1.1, y + dy), color=TANK, width=1.8)
        words(c, 0.75, y, "bed " + "12"[k])
        words(c, x + length + 1.3, y + 0.02, ["flow 1, time 1"] if k == 0 else ["flow 2,", "time 1"], pos="right")
    words(c, 6.7, 1.15, "The same time in both. If bed 2 converts more, the film has a part.")
    says(c, 13.35, 0.4, "drawn, not to scale")
