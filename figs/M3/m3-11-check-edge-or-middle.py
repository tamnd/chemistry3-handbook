"""M3, Chapter 11, Section 11.2. Check question: from which walls did the heat leave?"""

# names
from _m3 import page, rect, says, words
from _m3_11 import casting, wholes
from _micro import starts

from chb.figlib import FULL, MARK, figure
# end

H = 2.85


@figure("m3-11-check-edge-or-middle", size=(FULL, H), kind="drawing",
        alt="Three long cuts from wall to wall. In P long grains come from both walls and meet round grains in the middle. In Q long grains run from the left wall to the right one. In R all grains are round.")
def draw(c):
    page(c, FULL, H)
    W, S = 11.4, 1.65
    bars = {"P": casting(W, S, ball=3.0, pitch=0.42, seed=4)[:2], "Q": casting(W, S, right=False, pitch=0.42, seed=9)[:2], "R": (starts(62, W, S, seed=2, near=0.74), range(62))}
    for k, (name, (seeds, grain)) in enumerate(bars.items()):
        y0 = 5.2 - 2.15 * k
        wholes(c, seeds, grain, W, S, 1.2, y0, 1.0)
        rect(c, 1.2, y0, 1.2 + W, y0 + S, width=1.3, layer=MARK)
        words(c, 0.7, y0 + S / 2, r"\textbf{" + name + "}")
    says(c, 13.35, 0.4, "invented patterns")
