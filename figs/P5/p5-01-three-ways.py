"""P5, Chapter 1, fig:wlt-three-ways. Taken up, falls by itself, called."""

from _p5_01 import FULL, JUMP, MARK, SHAKE, figure, page, photon, say

H = 2.3


@figure("p5-01-three-ways", size=(FULL, H), kind="drawing",
        alt="Three pairs of levels. Left, a photon comes from the left, and the molecule goes from the lower to the upper level. Middle, the molecule goes down, and a photon leaves. Right, a photon comes, the molecule goes down, and two photons leave side by side.")
def draw(c):
    page(c, FULL, H)
    for k, words in enumerate(("taken up", "falls by itself", "called down")):
        x = 1.35 + 4.6 * k
        for y in (1.5, 4.2):
            c.segment((x, y), (x + 1.8, y), width=1.5)
        up = k == 0
        c.arrow((x + 0.9, 1.65 if up else 4.05), (x + 0.9, 4.05 if up else 1.65), color=SHAKE, width=1.7)
        c.circle((x + 0.9, 1.5 if up else 4.2), 0.13, color="muted", width=0.9, fill="white", layer=MARK)
        c.circle((x + 0.9, 4.2 if up else 1.5), 0.13, color=SHAKE, width=0.9, fill=SHAKE, layer=MARK)
        if k != 1:
            photon(c, (x - 1.25, 2.85), (x + 0.7, 2.85), JUMP, waves=6)
        for y in ((), (2.85,), (2.65, 3.05))[k]:
            photon(c, (x + 1.1, y), (x + 2.85, y), JUMP, waves=6)
        say(c, x + 0.9, 5.25, words, pos="center", size="normalsize")
        say(c, x + 0.9, 0.7, ("one packet less", "one packet more", "one packet more")[k], pos="center", color="mutedtext")
