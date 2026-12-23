"""P4, Chapter 8, fig:pas-summary-pass. The chapter on one page: map, count, height and width, and what can spoil it."""

from _p4_08 import BACK, FULL, INK, PASS, SMALL, USED, WAY, WAY_A, WAY_B, boxed, frame, page, text, the_map

from chb.figlib import figure

H = 3.3


@figure("p4-08-summary-pass", size=(FULL, H), kind="map",
        alt="A small map with a way over a pass. An arrow leads to the constant k with its three factors. From it two arrows lead to the height, delta H, and to the width, delta S. Below, three cards: some come back, "
            "some go through, some are not replaced.")
def summary(c):
    page(c, FULL, H)
    f = frame(c, (50, 230), (50, 230), (0.2, 3.3, 4.3, 7.4))
    the_map(c, f, (10, 25, 40, 60, 100, 200, 300, 400), 60)
    on = (WAY_A < 229) & (WAY_B < 229)
    c.path([f(a, b) for a, b in zip(WAY_A[on], WAY_B[on], strict=True)], color=WAY, width=2.0)
    c.circle(f(93, 93), 0.13, n=30, color=PASS, fill="white", width=1.6)
    text(c, 2.25, 7.75, "1. the map gives the pass", INK, size=SMALL)
    text(c, 9.1, 7.75, "2. the count at the pass gives the constant", INK, size=SMALL)
    c.arrow((4.5, 6.35), (5.3, 6.35), color=INK, width=1.4)
    c.label((9.1, 6.35), r"k = \frac{k_\mathrm{B}T}{h}\;\mathrm{e}^{-\Delta H^\ddagger/RT}\;\mathrm{e}^{\Delta S^\ddagger/R}", pos="center", color=PASS)
    c.arrow((8.6, 5.75), (7.2, 4.95), color=INK, width=1.0)
    c.arrow((10.4, 5.75), (11.4, 4.95), color=INK, width=1.0)
    boxed(c, 5.2, 3.45, 9.0, 4.85, "3. how high:", r"$\Delta H^\ddagger$ from the slope", color=USED, step=0.5)
    boxed(c, 9.4, 3.45, 13.3, 4.85, "4. how wide:", r"$\Delta S^\ddagger$ from far away", color=USED, step=0.5)
    text(c, 6.73, 2.55, "What can spoil it", BACK)
    for i, (a, b, k) in enumerate((("Some come back:", "the constant is smaller", USED), ("Some go through:", "the constant is larger", WAY), ("Some are not replaced:", "the constant is smaller", USED))):
        boxed(c, 0.1 + i * 4.5, 0.5, 4.35 + i * 4.5, 2.0, a, b, color=k, step=0.5)
