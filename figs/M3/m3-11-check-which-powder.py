"""M3, Chapter 11, Section 11.5. Check question: four pressed powders of the same oxide."""

# names
import math

from _m3 import CERAMIC, page, rect, says, words
from _m3_11 import settled

from chb.figlib import FULL, MARK, figure
# end

H = 1.9


@figure("m3-11-check-which-powder", size=(FULL, H), kind="particles",
        alt="Four square pictures at one scale. A: large round grains, evenly packed. B: small round grains, evenly packed. C: the same small grains, but in dense lumps with wide gaps between the lumps. D: large grains with small grains in the gaps between them.")
def draw(c):
    page(c, FULL, H)
    w, small, big = 2.9, 0.115, 0.33


    def lumps():
        """Small balls in close order inside five round lumps."""
        res = []
        for k, (x, y, r) in enumerate(((0.76, 0.76, 0.78), (2.18, 0.68, 0.74), (1.5, 2.0, 0.72), (0.38, 2.12, 0.55), (2.56, 2.12, 0.55))):
            turn = 0.5 * k
            for i in range(-9, 10):
                for j in range(-9, 10):
                    u, v = 2 * small * (i + 0.5 * j), 2 * small * math.sqrt(0.75) * j
                    p, q = u * math.cos(turn) - v * math.sin(turn), u * math.sin(turn) + v * math.cos(turn)
                    if math.hypot(p, q) <= r - small and small <= x + p <= w - small and small <= y + q <= w - small:
                        res.append((x + p, y + q, small))
        return res


    packs = (settled(w, w, [big] * 20, 3), settled(w, w, [small] * 160, 4), lumps(), settled(w, w, [big] * 15 + [small] * 40, 11))
    for k, (name, balls) in enumerate(zip("ABCD", packs)):
        x0, y0 = 0.35 + 3.29 * k, 0.95
        rect(c, x0, y0, x0 + w, y0 + w, width=1.3, layer=MARK)
        for x, y, r in balls:
            c.circle((x0 + x, y0 + y), r, fill="#F3DBBB", color=CERAMIC, width=1.0 if r > 0.2 else 0.7)
        words(c, x0 + w / 2, y0 + w + 0.3, r"\textbf{" + name + "}")
    says(c, 13.35, 0.35, "model")
