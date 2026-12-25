"""O3, Chapter 13: one pass two products."""

from _o3_13 import GREY, IN, INK, OUT, frame, page, profile, words
from chb.figlib import FULL, figure


@figure("o3-13-one-pass-two-products", size=(FULL, 2.2), aspect="auto", kind="energy-profile",
        alt="Two sketches. Left: from one valley two curves go over two passes of different heights to the products P and Q, and "
            "the difference of the passes is marked. Right: one curve goes over one pass, and at its lower end it splits into two "
            "curves that end at P and Q.")
def one_pass_two_products(c):
    page(c, FULL, 2.2)
    frame(c, 0.15, 0.75, 6.55, 5.45)
    frame(c, 6.85, 0.75, 13.25, 5.45)
    words(c, 3.35, 0.35, "a pass for each product")
    words(c, 10.05, 0.35, "one pass for both")
    profile(c, [(3.35, 2.6), (1.9, 4.2), (0.6, 1.3)], IN)
    profile(c, [(3.35, 2.6), (4.8, 4.8), (6.1, 1.6)], OUT, dash="dashed")
    words(c, 0.6, 1.02, "P", IN)
    words(c, 6.1, 1.28, "Q", OUT)
    c.segment((1.9, 4.2), (4.2, 4.2), color=GREY, width=0.6, dash="dotted")
    c.segment((3.9, 4.8), (4.8, 4.8), color=GREY, width=0.6, dash="dotted")
    c.arrow((4.05, 4.2), (4.05, 4.8), color=INK, width=0.8, both=True)
    words(c, 3.85, 4.55, "this decides", pos="left")
    profile(c, [(7.3, 2.6), (8.9, 4.5), (10.5, 2.6)])
    profile(c, [(10.5, 2.6), (12.4, 1.55)], IN)
    profile(c, [(10.5, 2.6), (12.4, 1.15)], OUT, dash="dashed")
    c.circle((10.5, 2.6), 0.1, fill=INK, color=None, layer=3)
    words(c, 11.55, 3.25, "here the way splits")
    c.segment((10.95, 3.02), (10.58, 2.72), color=GREY, width=0.6)
    words(c, 12.75, 1.62, "P", IN)
    words(c, 12.75, 1.1, "Q", OUT)
