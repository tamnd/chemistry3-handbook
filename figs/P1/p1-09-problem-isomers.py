"""P1, Chapter 9, fig:bon-problem-isomers. Two molecules C2H6O: ethanol and dimethyl ether, with each bond as a line."""

from chb.figlib import FULL, figure

HEAVY = ({"name": "ethanol", "chain": "CCO", "ends": 1}, {"name": "dimethyl ether", "chain": "COC", "ends": 0})


@figure("p1-09-problem-isomers", size=(FULL, 1.6), panels=2, kind="structure",
        alt="Two molecules made of two carbon atoms, six hydrogen atoms and one oxygen atom. Ethanol: a chain of carbon, "
            "carbon, oxygen, with a hydrogen atom on the oxygen. Dimethyl ether: a chain of carbon, oxygen, carbon, "
            "with three hydrogen atoms on each carbon.")
def problem_isomers(*panels):
    for c, m in zip(panels, HEAVY, strict=True):
        c.caption = m["name"]
        atoms, bonds = [], []
        for i, s in enumerate(m["chain"]):
            atoms.append((s, (i, 0)))
            if i:
                bonds.append(((i - 1, 0), (i, 0)))
            if s == "C":
                sides = [(i, 0.8), (i, -0.8)] + ([(-1, 0)] if i == 0 else []) + ([(3, 0)] if i == 2 else [])
            else:
                sides = [(3, 0)] if m["ends"] else []
            for p in sides:
                atoms.append(("H", p))
                bonds.append(((i, 0), p))
        names = [s for s, _ in atoms]
        assert [names.count(s) for s in "CHO"] == [2, 6, 1] and len(bonds) == 8
        for (x0, y0), (x1, y1) in bonds:
            u, v = 0.24 * (x1 - x0), 0.28 * (y1 - y0)
            c.segment((x0 + u, y0 + v), (x1 - u, y1 - v), width=1.2)
        for s, p in atoms:
            c.label(p, f"\\mathrm{{{s}}}", pos="center")
        c.view(-1.5, 3.5, -1.15, 1.15)
