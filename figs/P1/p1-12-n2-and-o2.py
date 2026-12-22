"""P1, Chapter 12, fig:mag-n2-and-o2. The 2p levels of N2 and of O2, filled."""

from _p1_12 import ladder, level, molecule_levels, order

from chb.figlib import FULL, figure


@figure("p1-12-n2-and-o2", size=(FULL, 2.45), kind="energy-profile",
        alt="Two level diagrams side by side. In N2 six electrons fill the two pi levels and the sigma level, and the two "
            "pi star levels are empty: order 3, no single electron. In O2 eight electrons fill sigma and the two pi "
            "levels, and each of the two pi star levels has one electron with the arrow up: order 2, two single electrons.")
def n2_and_o2(c):
    c.fixed = 1.0
    for x, atom, k, swap in ((0, r"\mathrm{N}", 3, True), (7.0, r"\mathrm{O}", 4, False)):
        rows = ladder(2 * k, swap)
        molecule_levels(c, x, 0, rows, k=1.25, size=0.48)
        for s in (-1, 1):
            # Hund's rule on the three 2p levels of the atom
            for i in range(3):
                arrows = ("ud" if i < k - 3 else "u") if s < 0 else ("ud" if i < k - 3 else "d")
                level(c, x + s * 2.35 + (i - 1) * 0.62, 0, 0.25, arrows=arrows, size=0.48)
            for _, y, n, _, _ in rows:
                w = 1.22 if s > 0 else 0.3 if n == 1 else 0.68   # on the right there is room for the names
                c.segment((x + s * 1.48, 0), (x + s * w, 1.25 * y), color="muted", width=0.5, dash="dashed")
            c.label((x + s * 2.35, -0.3), rf"2\mathrm{{p}}\ \text{{of}}\ {atom}", pos="below", gap=1, size="footnotesize")
        o, single = order(rows)
        c.label((x, 2.0), {3: r"\mathrm{N_2}", 4: r"\mathrm{O_2}"}[k], pos="above", gap=1)
        c.text((x, -1.75), f"order {o:.0f}, " + ("no single electron" if not single else "two single electrons"),
               pos="below", gap=2)
        assert (o, single) == {3: (3, 0), 4: (2, 2)}[k]
