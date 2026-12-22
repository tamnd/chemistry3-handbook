"""F4, Chapter 6, fig:dep-hw-chair. Beta-D-glucopyranose as the ring of Haworth and as a chair."""

from _f4_06 import draw_chair, haworth, page, ring_groups

from chb.figlib import FULL, figure

FULL_RING = ring_groups("structures/beta-d-glucose.yaml", (7, 6, 5, 4, 3, 2))


@figure("f4-06-haworth-and-chair", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Beta-D-glucose, C6H12O6, twice. As the ring of Haworth: OH up, down, up, down at carbons 1 to 4 and CH2OH up at "
            "carbon 5. As a chair with the same words up and down: all five large groups point outward.")
def haworth_and_chair(c):
    page(c, FULL, 2.1, low=0.0)
    big = {k: {w: n for w, n in two.items() if n != "H"} for k, two in FULL_RING.items()}
    for k, two in big.items():
        (way,) = two
        assert (way == "up") == (k % 2 == 1), "a large group is upright"
    haworth(c, (3.0, 2.95), FULL_RING, size=1.3, numbers={k: str(k) for k in range(1, 6)})
    draw_chair(c, (9.9, 2.95), big, size=1.45, high=0, letters={0: "O"}, numbers={k: str(k) for k in range(1, 6)}, line=1.1)
    c.text((3.0, 0.4), "Haworth", color="mutedtext")
    c.text((9.9, 0.4), "chair", color="mutedtext")
