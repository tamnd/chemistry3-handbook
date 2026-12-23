"""A2, Chapter 10, fig:crs-summary. COSY, HSQC and HMBC on one small chain."""

from _a2_10 import COSY, FULL, GREY, HMBC, HSQC, PROTON, STRUT, bend, figure, page
from chb.figlib import elements


@figure("a2-10-summary-three-maps", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three frames with the same chain of three carbon atoms and hydrogen atoms on them. COSY: a blue solid thread between two hydrogen atoms, three bonds. "
            "HSQC: a green thread from a hydrogen atom to its own carbon atom, one bond. HMBC: dashed orange arrows from a hydrogen atom to the next "
            "carbon atom and to the one after it, two and three bonds.")
def summary(c):
    page(c, FULL, 2.5)
    c.fixed = 1.0
    for k, (name, words, ink) in enumerate((("COSY", "H with H: two or three bonds", COSY), ("HSQC", "H with its own C: one bond", HSQC),
                                            ("HMBC", "H with C: two or three bonds", HMBC))):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 6.25, 0.15, color=GREY, width=0.8, fill="white")
        c.text((x0 + 2.16, 5.75), STRUT + name, size="large", color=ink)
        c.text((x0 + 2.16, 0.6), STRUT + words, size="footnotesize")
        a = [(x0 + 0.85 + 1.31 * j, 2.3) for j in range(3)]
        h = [(p[0], 3.75) for p in a[:2]]
        for p, q in ((a[0], a[1]), (a[1], a[2]), (a[0], h[0]), (a[1], h[1])):
            c.segment(p, q, color="ink", width=2.2)
        if k == 0:
            c.path(bend(h[0], h[1], 0.5, (0.36, 0.36)), color=COSY, width=2, arrow="<->")
        if k == 1:
            for p, q in zip(h, a[:2], strict=True):
                c.path(bend(p, q, 0.42, (0.36, 0.45)), color=HSQC, width=2, arrow="->")
        if k == 2:
            c.path(bend(h[0], a[1], 0.12, (0.36, 0.45)), color=HMBC, width=2, dash="dashed", arrow="->")
            c.path(bend(h[0], a[2], 1.0, (0.36, 0.45)), color=HMBC, width=2, dash="dashed", arrow="->")
        for p in a:
            elements.atom(c, p, "C", 0.4)
        for p in h:
            elements.atom(c, p, "H", 0.3)
