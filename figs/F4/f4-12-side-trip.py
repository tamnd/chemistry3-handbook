"""F4, Chapter 12, fig:smi-side. The walk through propan-2-ol: out to the oxygen and back, then on to the last carbon."""

from _f4_12 import MARK, PLUS, graph, line, molecules, page, text, trail, write

from chb.figlib import WIDE, figure

PROPANOL = molecules.structure("structures/propan-2-ol.yaml")
LINE = write(PROPANOL, [1, 2, 3, 4])
assert text(LINE) == "CC(O)C"


@figure("f4-12-side-trip", size=(WIDE, 1.75), aspect="auto", kind="drawing",
        alt="Four discs: a carbon in the middle with a carbon at the left, an oxygen above and a carbon at the right. The walk goes from the left "
            "carbon to the middle, up to the oxygen, back along a dashed arrow, and on to the right carbon. The line at the right is C, C, O in "
            "brackets, C, and the dashed way back stands at the closing bracket.")
def side_trip(c):
    page(c, WIDE, 1.75)
    g = graph(c, PROPANOL, (2.8, 2.25), bond=1.5, r=0.29)
    trail(c, g, LINE, mol=PROPANOL)
    (x, y0), (_, y1) = g.atom(2), g.atom(3)
    c.arrow((x + 0.17, y1 - 0.31), (x + 0.17, y0 + 0.31), color=PLUS, width=1.8, dash="dashed")
    at = line(c, 6.1, 2.3, LINE, pitch=0.55, size="Large")
    for t, u in zip(LINE, at, strict=True):
        if t.kind == "atom":
            c.text((u, 1.65), str(t.step), color=MARK, size="footnotesize")
    c.arrow((at[2], 3.3), (at[2], 2.75), color=PLUS, width=1.2)
    c.arrow((at[4], 3.3), (at[4], 2.75), color=PLUS, width=1.2)
    c.text((at[2] - 0.1, 3.55), r"\strut out", color=PLUS)
    c.text((at[4] + 0.1, 3.55), r"\strut back", color=PLUS)
