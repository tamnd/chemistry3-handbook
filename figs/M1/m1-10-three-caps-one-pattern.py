"""M1, Chapter 10: three caps one pattern."""

from _m1_10 import ONE, THREE, TWO, lines, page, strand, words

from chb.figlib import FULL, figure


H = 2.75


@figure("m1-10-three-caps-one-pattern", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with three rows: a nitroxide, a halogen atom and a sulfur group. Warmth opens the first, a copper ion the second, another growing chain the third. The cap goes free into the "
            "liquid, to the copper ion or to the other chain. What stays in the product is the cap, bromine and traces of metal, or a sulfur group with colour.")
def table(c):
    page(c, FULL, H)
    widths, high = (4.3, 2.7, 2.9, 3.2), 1.22
    x0, y0 = 0.18, 6.75
    rows = ((("what sleeps",), ("what opens it",), ("where the cap goes",), ("what stays",)),
            (r"$\mathrm{O{-}NR_2}$", ("warmth",), ("into the liquid",), ("the cap",)),
            (r"$\mathrm{Br}$", ("a copper ion",), ("to the copper ion",), ("the bromine atom,", "traces of metal")),
            (r"$\mathrm{S{-}C(Z){=}S}$", ("another", "growing chain"), ("to the other chain",), ("the sulfur group", "and its colour")))
    for r, row_ in enumerate(rows):
        top = y0 - (0.75 + (r - 1) * high * 1.45 if r else 0)
        h = high * 1.45 if r else 0.75
        x = x0
        for j, (w, t) in enumerate(zip(widths, row_, strict=True)):
            m = top - h / 2
            if r and j == 0:
                words(c, x + 0.05, m + 0.42, ("a nitroxide", "a halogen atom", "a relay with sulfur")[r - 1], (ONE, TWO, THREE)[r - 1], "right")
                p = strand(c, x + 0.1, m - 0.25, 5, "", start=False, step=0.27, r=0.1)
                c.segment((p[0] - 0.17, p[1]), (p[0] + 0.12, p[1]), color="ink", width=1.0)
                words(c, p[0] + 0.17, p[1], t, "ink", "right")
            else:
                lines(c, x + 0.05, m, t, "ink" if r else "mutedtext", "right")
            x += w
        c.segment((x0, top - h), (x0 + sum(widths), top - h), color="ink" if r in (0, 3) else "light", width=0.9 if r in (0, 3) else 0.6)
    c.segment((x0, y0), (x0 + sum(widths), y0), color="ink", width=0.9)
