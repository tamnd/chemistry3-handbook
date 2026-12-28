"""T4, Chapter 1, Section 2. The five substances C7H9N with a benzene ring."""

from _t4_01 import FULL, NITROGEN, figure, page, ring, words

H = 1.75
NH2, ME = r"$\mathrm{NH_2}$", r"$\mathrm{CH_3}$"


@figure("t4-01-same-atoms-other-shape", size=(FULL, H), kind="structure",
        alt="Five structures with a benzene ring. In three of them the ring carries N H 2 and C H 3: side by side in ortho-toluidine, one place further in meta-toluidine, opposite each other in para-toluidine. In benzylamine the ring carries C H 2 N H 2. In N-methylaniline it carries N H C H 3.")
def way(c):
    page(c, FULL, H)
    x, y, r = [1.15, 3.95, 6.7, 9.3, 12.0], 2.4, 0.52
    ring(c, x[0], y, r, groups=[(0, NH2)], group=NITROGEN)
    ring(c, x[0], y, r, groups=[(1, ME)])
    ring(c, x[1], y, r, groups=[(0, NH2)], group=NITROGEN)
    ring(c, x[1], y, r, groups=[(2, ME)])
    ring(c, x[2], y, r, groups=[(0, NH2)], group=NITROGEN)
    ring(c, x[2], y, r, groups=[(3, ME)])
    for k, (a, b) in ((3, (r"\mathrm{CH_2}", r"\mathrm{NH_2}")), (4, (r"\mathrm{NH}", r"\mathrm{CH_3}"))):
        ring(c, x[k], y, r, groups=[(0, f"${a}$")], group=NITROGEN if k == 4 else "ink")
        c.segment((x[k] + 0.36, y + r + 0.65), (x[k] + 0.62, y + r + 0.65), width=1.1)
        c.text((x[k] + 0.66, y + r + 0.65), f"${b}$", pos="right", gap=0.5, color=NITROGEN if k == 3 else "ink")
    for u, name in zip(x, (["ortho-", "toluidine"], ["meta-", "toluidine"], ["para-", "toluidine"], ["benzylamine"], ["N-methyl-", "aniline"])):
        words(c, u, 0.5, name)
