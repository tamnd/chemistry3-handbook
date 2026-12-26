"""A3, Chapter 14: coin with three layers."""

from _a3_14 import GREY, METAL, lines, page, rect, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-coin-with-three-layers", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A cut through a coin, from the side. The ring at both ends is one alloy. The middle has three layers: nickel brass "
            "above, nickel, and nickel brass below. Thin orange lines run along the upper and the lower face.")
def coin_with_three_layers(c):
    page(c, FULL, 2.1)
    ring, brass, nickel = tint(METAL, 0.55), "#E9C46A", tint(GREY, 0.8)
    rect(c, 0.6, 1.7, 3.2, 3.5, ring)
    rect(c, 10.26, 1.7, 12.86, 3.5, ring)
    rect(c, 3.2, 1.7, 10.26, 2.25, brass)
    rect(c, 3.2, 2.25, 10.26, 2.95, nickel)
    rect(c, 3.2, 2.95, 10.26, 3.5, brass)
    for y in (1.64, 3.56):
        c.segment((0.6, y), (12.86, y), color="#EA580C", width=2.4, layer=4)
    words(c, 6.73, 3.22, "nickel brass")
    words(c, 6.73, 2.6, "nickel")
    words(c, 6.73, 1.97, "nickel brass")
    lines(c, 1.9, 2.81, ["75 % copper", "25 % nickel"])
    lines(c, 11.56, 2.81, ["75 % copper", "25 % nickel"])
    words(c, 1.9, 1.15, "ring")
    words(c, 11.56, 1.15, "ring")
    words(c, 6.73, 1.15, "middle")
    words(c, 6.73, 4.65, "X-rays look only this deep", "#B45309")
    c.arrow((6.73, 4.4), (6.73, 3.68), color="#B45309", width=1.1)
    words(c, 13.3, 0.45, "not to scale", "mutedtext", "left")
