"""T6, Chapter 13, section 3. One works, one is cleaned."""

from _t6 import LINE, MADE, TANK, TUBE, block, curve, page, plot, rect, says, words
from _t6_13 import bed, left, turned

from chb.figlib import BACK, FULL, figure

H = 3.3


@figure("t6-13-two-beds-in-turn", size=(FULL, H), kind="drawing",
        alt="Above, two beds side by side. The feed runs through the left one, and the product comes out. The right one gets a cleaning gas with a little oxygen, and carbon dioxide comes out. Below, two saw-tooth curves over three rounds: while one bed works and its conversion falls, the other one is cleaned, and then they swap.")
def draw(c):
    page(c, FULL, H)
    for x0, title, a, gas, out, col in ((0.3, "bed 1 works", 0.6, "feed", "product", LINE), (7.0, "bed 2 is cleaned", 0.35, "a little oxygen", "carbon dioxide", MADE)):
        rect(c, x0 + 1.55, 5.75, x0 + 4.55, 6.85, colour=LINE, width=1.8, fill="#ffffff", layer=BACK)
        bed(c, x0 + 1.6, 5.8, x0 + 4.5, 6.8, lambda s, a=a: a, r=0.16)
        c.arrow((x0 + 0.45, 6.3), (x0 + 1.45, 6.3), color=col, width=1.6)
        c.arrow((x0 + 4.65, 6.3), (x0 + 5.65, 6.3), color=col, width=1.6)
        words(c, x0 + 3.05, 7.3, title)
        words(c, x0 + 0.65, 5.45, gas, colour="mutedtext")
        words(c, x0 + 5.3, 5.45, out, colour="mutedtext")
    at = plot(c, (1.4, 1.25, 10.9, 4.2), (0, 6), (0, 1), (0, 1, 2, 3, 4, 5, 6), (0, 0.5, 1), "time, in halves of a round", "conversion", grid=False)
    for k in range(6):
        col = TUBE if k % 2 == 0 else TANK
        block(c, at, k, k + 1, 1.0, col, share=0.92, width=0.0)
        curve(c, at, lambda t, k=k: turned(3.0 * 0.97 ** (k // 2) * left(t - k, 0.8)), k, k + 1, colour=col, width=2.4, dash="solid" if k % 2 == 0 else "dashed")
        words(c, *at(k + 0.5, 0.2), f"bed {1 + k % 2}", colour=col)
    says(c, 13.35, 0.2, "invented, not to scale")
