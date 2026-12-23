"""P4, Chapter 13, fig:jum-three-ways-of-a-push. Heat, pressure, a field, and what each of them needs."""

from _p4_13 import BACK, FULL, LIGHT, PUSH, USED, bulb, card, cell, lines, page, pt, way

from chb.figlib import figure


@figure("p4-13-three-ways-of-a-push", size=(FULL, 2.5), kind="drawing",
        alt="Three cards. Heat: a small cell with waves of warmth, it needs a reaction that takes up or gives off heat. Pressure: a cell with a piston and an arrow down, it needs a change of the volume. A "
            "field: two plates with plus and minus and two ions between them that go apart, it needs ions.")
def three(c):
    page(c, FULL, 2.5)
    heads = (("heat", "the reaction must have", "a heat"), ("pressure", "the reaction must change", "the volume"), ("a strong field", "the partners must be", "ions"))
    for i, (head, one, two) in enumerate(heads):
        x0 = 0.05 + 4.5 * i
        card(c, x0, 0.1, x0 + 4.35, 5.65)
        c.text((x0 + 2.17, 5.97), head, pos="center", color=PUSH)
        lines(c, x0 + 2.17, 1.0, one, two)
    cell(c, 2.2, 2.0, 1.3, 2.3, USED, 0.75)
    for x in (1.0, 3.4):
        s = 1 if x < 2 else -1
        for y in (2.5, 3.2, 3.9):
            c.path([*[(x - 0.35 * s + 0.09 * k * s, y + (0.1 if k % 2 else -0.1)) for k in range(6)], (x + 0.15 * s, y), (x + 0.45 * s, y)], color=PUSH, width=1.3, arrow="->")
    cell(c, 6.7, 1.8, 1.3, 2.3, USED, 0.6)
    c.polygon([(6.07, 3.64), (7.33, 3.64), (7.33, 3.9), (6.07, 3.9)], fill="white", width=1.1)
    way(c, (6.7, 5.2), (6.7, 3.98), color=PUSH, width=2.6)
    for x, sign in ((9.75, "+"), (12.6, "-")):
        c.segment((x, 2.0), (x, 4.7), width=3.0)
        c.label((x, 5.05), sign, pos="center", color=PUSH, size="normalsize")
    pt.molecule(c, (11.9, 3.35), "H3O+", 0.3, 0)
    pt.molecule(c, (10.45, 3.35), "OH-", 0.3, 180)
    way(c, (11.55, 2.45), (12.25, 2.45), color=PUSH, width=1.4)
    way(c, (10.75, 2.45), (10.05, 2.45), color=PUSH, width=1.4)
