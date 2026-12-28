"""B2, Chapter 11, fig:mtc-lab-strips. The track and the three strips of the paper lab."""

from _b2_11 import LABEL, PHOSPHATE, SMALL, TURN, page, rect, say, tint
from chb.figlib import FULL, figure

H = 3.0


@figure("b2-11-lab-ring-and-thirds", size=(FULL, H), kind="drawing",
        alt="Above, a line of 24 centimetres, drawn smaller, with marks at 8, 16 and 24 centimetres and the word ATP on each mark. Under it three "
            "strips of paper of the same length, divided into 8, 10 and 14 fields. Widths of the fields: 3.0, 2.4 and 1.7 centimetres. A finger "
            "stands at the left end.")
def draw(c):
    page(c, FULL, H)
    x0, s = 2.5, 0.42
    c.segment((x0, 5.95), (x0 + 24 * s, 5.95), width=1.6)
    for v in (0, 8, 16, 24):
        c.segment((x0 + v * s, 5.75), (x0 + v * s, 6.15), width=1.4)
        say(c, x0 + v * s, 5.45, f"{v} cm" if v else "0", size=SMALL)
        if v:
            say(c, x0 + v * s, 6.6, r"\textbf{ATP}", color=PHOSPHATE)
    for v in (8, 16):
        c.segment((x0 + v * s, 5.2), (x0 + v * s, 0.75), color=PHOSPHATE, width=0.8, dash="dashed")
    say(c, x0 - 0.3, 5.95, "the track", "left")
    for y, n, w in ((4.05, 8, 3.0), (2.5, 10, 2.4), (0.95, 14, 1.7)):
        edges = [min(24.0, w * k) for k in range(n)] + [24.0]
        for a, b in zip(edges, edges[1:], strict=False):
            rect(c, x0 + a * s, y, x0 + b * s, y + 0.84, tint(TURN, 0.8), TURN, 1.1)
        say(c, x0 - 0.3, y + 0.62, f"{n} teeth", "left")
        say(c, x0 - 0.3, y + 0.18, f"{w:.1f} cm each", "left", "mutedtext", SMALL)
    c.arrow((x0, 7.35), (x0, 6.3), color=LABEL, width=2.2)
    say(c, x0 + 0.2, 7.2, "the finger starts here", "right", LABEL)
    say(c, x0 + 12 * s, 0.35, "drawn smaller than the paper", color="mutedtext", size=SMALL)
