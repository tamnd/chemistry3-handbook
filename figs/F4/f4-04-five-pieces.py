"""F4, Chapter 4, fig:cpx-five. One formula unit of K4[Fe(CN)6] in water: the true count of pieces and two wrong ones."""

import random

from _f4_complex import HUE, METAL, SIX, brackets, math, page, plain, tint
from _f4_tags import MARK, cross, hook

from chb.figlib import FULL, figure

COLOURS = "real"
WIDE, HIGH, LOW = 4.1, 4.3, 1.45
C, N, K, CN = "#475569", HUE["NH3"], "#7C3AED", HUE["CN"]


def disc(c, p, words, colour, r):
    c.circle(p, r, fill=tint(colour, 0.76) if colour != METAL else METAL, color="ink" if colour == METAL else colour, width=1.0)
    c.label(p, words, pos="center", size="footnotesize", tick=True)


def whole(c, x, y):
    """The complex with its thirteen atoms: from the iron outwards, first the carbon and then the nitrogen."""
    for u, v in SIX:
        d = math.hypot(u, v)
        inner, outer = ((x + s * u / d, y + s * v / d) for s in (0.64, 1.13))
        plain(c, (x, y), inner, 0.28, 0.2)
        c.segment(inner, outer, width=1.4)
        disc(c, outer, r"\mathrm{N}", N, 0.2)
        disc(c, inner, r"\mathrm{C}", C, 0.2)
    disc(c, (x, y), r"\mathrm{Fe}", METAL, 0.28)


def spread(n, apart, seed):
    """n places in the box, none nearer than `apart` to another one."""
    rnd = random.Random(seed)
    while True:
        out = []
        for _ in range(4000):
            p = (rnd.uniform(0.36, WIDE - 0.36), rnd.uniform(0.36, HIGH - 0.36))
            if all(math.dist(p, q) > apart for q in out):
                out.append(p)
                if len(out) == n:
                    return out


BESIDE = ((0.36, 3.2), (0.38, 0.75), (3.74, 2.0), (3.7, 0.55))      # the four potassium ions outside the bracket
ION = (r"\mathrm{K}^+", K, 0.27)
PANELS = (
    (5, "the complex stays whole", [ION] * 4),
    (11, "the cyanides come off", [ION] * 4 + [(r"\mathrm{Fe}^{2+}", METAL, 0.32)] + [(r"\mathrm{CN}^-", CN, 0.32)] * 6),
    (17, "the cyanides break too", [ION] * 4 + [(r"\mathrm{Fe}", METAL, 0.28)] + [(r"\mathrm{C}", C, 0.22)] * 6
     + [(r"\mathrm{N}", N, 0.22)] * 6),
)
for count, _, pieces in PANELS:
    assert count == len(pieces) + (count == 5)      # the whole complex is one piece


@figure("f4-04-five-pieces", size=(FULL, 2.36), aspect="auto", kind="particles",
        alt="Three boxes of water with the same seventeen atoms. First box, marked right: four potassium ions and one whole "
            "complex in square brackets with the charge four minus, an iron with six carbons round it and a nitrogen behind "
            "each carbon, five pieces. Second box, marked wrong: four potassium ions, one iron ion and six cyanide "
            "ions, eleven pieces. Third box, marked wrong: four potassium ions, one iron, six carbons and six nitrogens, all apart, seventeen pieces.")
def five_pieces(c):
    page(c, FULL, 2.36)
    for k, (count, words, pieces) in enumerate(PANELS):
        x0 = 0.12 + k * (WIDE + 0.52)
        c.rounded_rect(x0, LOW, x0 + WIDE, LOW + HIGH, 0.1, fill="#EFF6FF", width=1.0)
        if count == 5:
            whole(c, x0 + WIDE / 2, LOW + HIGH / 2)
            brackets(c, x0 + WIDE / 2, LOW + HIGH / 2, r"4-", w=1.32, h=1.52)
        at = BESIDE if count == 5 else spread(len(pieces), (0, 0.86, 0.7)[k], 7)
        for (u, v), (tex, colour, r) in zip(at, pieces):
            disc(c, (x0 + u, LOW + v), tex, colour, r)
        mid = x0 + WIDE / 2
        (hook if count == 5 else cross)(c, mid - 1.15, 0.98)
        c.text((mid + 0.12, 0.98), f"{count} pieces", color=MARK if count == 5 else "ink")
        c.text((mid, 0.42), words, color="muted")
