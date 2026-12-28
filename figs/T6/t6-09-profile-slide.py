"""T6, Chapter 9, section 3. The profile in a slab with the modulus 2, and the part that works. The moving figure hangs on this one."""

# names
from _t6 import A, curve, page, rect, says, simpson, under, words
from _t6_09 import CLAY, depth, level, same, shades, slab

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-09-profile-slide", size=(FULL, H), kind="graph",
        alt="A graph of the level of A in half a slab, from the middle to the open side, for the modulus 2. The curve starts at 0.27 in the middle and rises to 1 at the open side. The area below the curve is shaded and has 48 percent of the whole box. Beside it the slab itself, dark at the open side and pale in the middle.")
def way(c):
    page(c, FULL, H)
    p, box = 2.0, (1.3, 1.75, 8.3, 6.1)
    at = depth(c, box, "")
    under(c, at, lambda s: level(p, s), 0, 1, A)
    curve(c, at, lambda s: level(p, s), 0, 1, colour=A, width=2.4)
    same(simpson(lambda s: level(p, s), 0, 1), slab(p), 6)
    words(c, 6.55, 2.6, r"48 \%")
    words(c, 1.6, 2.2, "0.27", pos="right", gap=0)
    words(c, 11.1, 5.9, r"$\varphi = 2$")
    for i in range(2):
        a, b = (9.2, 11.1) if i else (13.0, 11.1)
        shades(c, *((min(a, b), 3.0, max(a, b), 5.3)), (lambda s: level(p, 1 - s)) if i else (lambda s: level(p, s)), n=30)
    rect(c, 9.2, 3.0, 13.0, 5.3, colour=CLAY, width=1.6)
    c.segment((11.1, 2.85), (11.1, 5.45), width=1.0, dash="dashed")
    words(c, 11.1, 2.55, "the whole slab")
    words(c, 11.1, 1.7, [r"Share that works: 0.48"])
    says(c, 13.35, 0.45, "model")
