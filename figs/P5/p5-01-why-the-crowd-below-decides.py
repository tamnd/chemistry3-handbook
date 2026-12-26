"""P5, Chapter 1, fig:wlt-why-the-crowd-below-decides. Ten below, two above, and the same chance for each."""

from _p5_01 import FULL, JUMP, MARK, SHAKE, figure, page, photon, say, says

H = 2.5


@figure("p5-01-why-the-crowd-below-decides", size=(FULL, H), kind="drawing",
        alt="Two levels with ten molecules on the lower and two on the upper one. Five arrows go up and one goes down. From the left twelve packets come, and on the right eight go on.")
def draw(c):
    page(c, FULL, H)
    low, high = 1.2, 4.7
    for y, words in ((low, "10 molecules"), (high, "2 molecules")):
        c.segment((3.4, y), (10.0, y), width=1.5)
        say(c, 10.15, y, words)
    for k in range(10):
        c.circle((3.8 + 0.64 * k, low + 0.17), 0.14, color=SHAKE, width=0.6, fill=SHAKE if k % 2 else "white", layer=MARK)
    for k in range(5):
        c.arrow((4.44 + 1.28 * k, low + 0.4), (4.44 + 1.28 * k, high - 0.08), color=SHAKE, width=1.4)
    for k, x in enumerate((5.08, 7.64)):
        c.circle((x, high + 0.17), 0.14, color=SHAKE, width=0.6, fill=SHAKE if k else "white", layer=MARK)
    c.arrow((7.64, high - 0.05), (7.64, low + 0.4), color=JUMP, width=1.4)
    for k in range(12):
        photon(c, (0.3, 1.45 + 0.27 * k), (2.9, 1.45 + 0.27 * k), JUMP, waves=8, height=0.05, width=0.7, head=0.15)
    for k in range(8):
        photon(c, (10.6, 1.95 + 0.27 * k), (13.2, 1.95 + 0.27 * k), JUMP, waves=8, height=0.05, width=0.7, head=0.15)
    say(c, 1.6, 0.6, "12 come", pos="center", color=JUMP)
    say(c, 11.9, 0.6, "8 go on", pos="center", color=JUMP)
    say(c, 6.7, 5.7, "one of two is hit, below and above", pos="center", color="mutedtext")
    say(c, 6.7, 0.6, "5 up, 1 down", pos="center", color=SHAKE)
    says(c, 13.4, 5.7, "invented")
