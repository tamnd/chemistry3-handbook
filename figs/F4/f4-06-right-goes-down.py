"""F4, Chapter 6, fig:dep-right-down. From the ladder of D-glucose to the ring, rung by rung."""

from _f4_06 import cross, haworth, ladder, page, ring_groups

from chb.figlib import FULL, figure


@figure("f4-06-right-goes-down", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="At the left the ladder of D-glucose with OH right, left, right at rungs 2, 3 and 4. At the right the ring: OH down at "
            "carbon 2, up at carbon 3, down at carbon 4, and CH2OH up at carbon 5. The OH groups at the right are in one "
            "colour in both drawings, and the one at the left in another.")
def right_goes_down(c):
    page(c, FULL, 2.35, low=0.0)
    way = ladder("structures/glucose-open.yaml", (2, 3, 5, 7, 9, 11))
    full = ring_groups("structures/beta-d-glucose.yaml", (7, 6, 5, 4, 3, 2))
    for k, w in zip((2, 3, 4), way):
        assert full[k]["down" if w == "right" else "up"] == "OH", (k, w)
    p = cross(c, (2.7, 4.6), [("H", "OH") if w == "right" else ("OH", "H") for w in way], "CHO", "CH2OH", arm=0.8, step=0.85,
              numbers=(2, 3, 4, 5), tint_oh={0: "series2", 1: "series1", 2: "series2"})
    for q, w in zip(p[:3], way):
        c.text((4.75, q[1]), w, color="series2" if w == "right" else "series1")
        c.arrow((5.4, q[1]), (6.05, q[1]), color="muted")
        c.text((6.7, q[1]), "down" if w == "right" else "up", color="series2" if w == "right" else "series1")
    shown = {k: dict(two) for k, two in full.items() if k != 1}
    haworth(c, (10.4, 3.2), shown, size=1.3, numbers={k: str(k) for k in range(1, 6)},
            colors={(2, "down"): "series2", (3, "up"): "series1", (4, "down"): "series2"})
    c.text((2.7, 0.4), "the ladder", color="mutedtext")
    c.text((10.4, 0.4), "the ring", color="mutedtext")
