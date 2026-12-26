"""F7, Chapter 10, fig:cmb-another-atom. The sum for the row E from each of the three atoms."""

from _f7_10 import HYDROGEN, beads, page, polar, small, total

from chb.figlib import FULL, figure


@figure("f7-10-start-from-another-atom", size=(FULL, 1.6), kind="drawing",
        alt="Three triangles from above, with a plus between them and an equal sign at the end. From atom 1 come 2, minus 1, minus 1. From atom 2 come minus 1, 2, minus 1. From atom 3 come minus 1, minus 1, 2. The sum is a triangle with three zeros.")
def another(c):
    page(c, FULL, 1.6)
    sets = [small(total("C3v", HYDROGEN, "E", start=k)) for k in range(3)]
    assert sets == [(2, -1, -1), (-1, 2, -1), (-1, -1, 2)]
    sets.append(tuple(sum(x) for x in zip(*sets, strict=True)))
    for k, values in enumerate(sets):
        at = (1.35 + 3.5 * k, 2.35)
        beads(c, at, 0.85, values, big=0.42)
        if k < 3:
            c.text((at[0], 0.4), f"from atom {k + 1}", size="small")
            c.label((at[0] + 1.85, 2.35), "+" if k < 2 else "=", pos="center", size="large")
        else:
            for j in range(3):
                c.text(polar(1.15, 120 * j, at), "0", size="small")
            c.text((at[0], 0.4), "nothing", size="small")
