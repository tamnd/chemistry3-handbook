"""T6, Chapter 9, section 3, check question. Three slabs P, Q and R on the curve."""

# names
from _t6 import BACK, page, ring, says, words
from _t6_09 import loglog, modulus, slab, trace

from chb.figlib import FULL, figure
# end

H = 2.8


@figure("t6-09-check-read-eta", size=(FULL, H), kind="graph",
        alt="The curve of the effectiveness factor of a slab, both axes with powers of ten and finer lines at 2 and 5. Three open rings lie on it: P at the modulus 0.2, Q at 2 and R at 20.")
def way(c):
    page(c, FULL, H)
    at = loglog(c, (3.0, 1.55, 10.6, 5.9), (-1, 2), (-2, 0.15), r"modulus $\varphi$", r"$\eta_\mathrm{eff}$")
    for k in range(-1, 2):
        for m in (2, 5):
            c.segment(at(m * 10.0 ** k, 0.01), at(m * 10.0 ** k, 10 ** 0.15), color="light", width=0.4, layer=BACK)
            if k < 0:
                c.segment(at(0.1, m * 10.0 ** k), at(100, m * 10.0 ** k), color="light", width=0.4, layer=BACK)
                words(c, 2.9, at(0.1, m * 10.0 ** k)[1], str(m / 10), pos="left", gap=1.5, colour="mutedtext")
    for m in (2, 5):
        c.segment(at(0.1, m * 0.01), at(100, m * 0.01), color="light", width=0.4, layer=BACK)
    trace(c, at, slab, 0.1, 100, width=2.2)
    for p, t in ((0.2, "P"), (2, "Q"), (20, "R")):
        x, y = at(p, slab(p))
        ring(c, x, y, r=0.11)
        words(c, x + 0.3, y + 0.32, t)
    says(c, 13.35, 0.4, "invented slabs on the model curve")
