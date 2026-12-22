"""F4, Chapter 7, fig:arr-nothing-happens. Two drawings of the acetate ion, and the lengths that were measured in a crystal."""

from _f4_arrows import arrow
from _f4_tags import page, tint

from chb.figlib import FULL, figure, molecules

H = 2.05
CRYSTAL = {"acid": (132.08, 121.56), "acetate": (125.94, 125.94)}     # pm: cod2008187 and cod4500141
assert [round(x) for x in CRYSTAL["acetate"]] == [126, 126]


@figure("f4-07-nothing-happens", size=(FULL, H), aspect="auto", kind="structure",
        alt="On the left two drawings of the acetate ion with a two-headed arrow between them. In the first the upper oxygen atom "
            "has two lines and the lower one has one line, a third lone pair and the minus sign. In the second they are "
            "exchanged. On the right the ion as it was measured: both bonds from carbon to oxygen are 126 pm long.")
def nothing_happens(c):
    page(c, FULL, H)
    y = 2.6
    two = molecules.mechanism("mechanisms/ethanoate-two-drawings.yaml")
    molecules._place(c, 0.1, y, lambda cc, p: molecules.state(cc, two, 1, p, bond=0.95, arrows=False, letters=(1,)))
    arrow(c, "resonance", (2.75, y), 1.1, "accent", 1.2)
    molecules._place(c, 4.2, y, lambda cc, p: molecules.state(cc, two, 2, p, bond=0.95, arrows=False, letters=(1,)))
    c.segment((7.3, 0.6), (7.3, 4.6), color="light", width=0.8)
    # the ion of the crystal: the angles of the record, one kind of line for both bonds
    a, k = (9.6, y), 1.45
    o = [(a[0] + k * 0.5, a[1] + s * k * 0.866) for s in (1, -1)]
    m = (a[0] - 1.15, a[1])
    c.segment(m, a, width=5.0, color=tint("ink", 0.6))
    for q in o:
        c.segment(a, q, width=7.0, color=tint("accent", 0.45))
    for q, s, r, col in ((m, "C", 0.3, "ink"), (a, "C", 0.3, "ink"), (o[0], "O", 0.33, "#BE123C"), (o[1], "O", 0.33, "#BE123C")):
        c.circle(q, r, fill=tint(col, 0.7), color="ink", width=0.7)
        c.label(q, r"\mathrm{%s}" % s, pos="center")
    for s in (1, -1):
        c.label((a[0] + 0.72, a[1] + s * 0.62), r"126\,\mathrm{pm}", pos="right", gap=0, color="accent")
    c.text((3.4, 0.3), "two drawings", color="muted")
    c.text((9.9, 0.3), "one ion, measured", color="muted")
