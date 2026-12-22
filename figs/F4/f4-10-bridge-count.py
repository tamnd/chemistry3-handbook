"""F4, Chapter 10, fig:rin-bridges. Bicyclo[2.2.1]heptane: two heads, three bridges, and the parts of the name."""

from chb.figlib import FULL, figure, molecules

from _f4_hetero import beside
from _f4_ring import COUNT, MARK, MINUS, PLUS, page, skeleton
from _f4_skel import dots
from _f4_tags import word

MOL = molecules.structure("structures/bicyclo-2-2-1-heptane.yaml")
WAY = (3, 4, 5, 6, 1, 2, 7)                                       # the atoms of places 1 to 7
HEADS, BRIDGES = (3, 6), (((4, 5), COUNT), ((1, 2), MARK), ((7,), PLUS))
assert [n + 1 for n in range(7) if len(MOL._near(n)) == 3] == sorted(HEADS)
for bridge, _ in BRIDGES:
    assert all({m + 1 for m in MOL._near(n - 1)} <= set(HEADS) | set(bridge) for n in bridge)
assert [len(b) for b, _ in BRIDGES] == [2, 2, 1] and 2 + sum(len(b) for b, _ in BRIDGES) == len(MOL.atoms) == 7
assert [WAY.index(h) + 1 for h in HEADS] == [1, 4]
PARTS = (("bicyclo", 1.65, "#475569", ""), ("[2.", 0.75, COUNT, ""), ("2.", 0.6, MARK, ""), ("1]", 0.65, PLUS, ""), ("heptane", 1.75, MINUS, ""))
assert "".join(p[0] for p in PARTS) == "bicyclo[2.2.1]heptane"


@figure("f4-10-bridge-count", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="A cage of seven carbon atoms. The heads, 1 on the left and 4 on the right, have a dot. Three bridges join them: 2 and 3 below, 5 and 6 in "
            "the middle, and 7 on top. On the right the name bicyclo[2.2.1]heptane in tags, and the sum 2 plus 2 plus 1 plus 2 is 7.")
def bridge_count(c):
    page(c, FULL, 2.3)
    d = skeleton(c, MOL, (3.3, 3.05), 1.75)
    for bridge, ink in BRIDGES:
        path = [HEADS[0], *(bridge if bridge[0] - 1 in MOL._near(HEADS[0] - 1) else bridge[::-1]), HEADS[1]]
        for a, b in zip(path, path[1:], strict=False):
            c.segment(d.atom(a), d.atom(b), color=ink, width=2.4)
    dots(c, d, HEADS, "#1E293B", r=0.13)
    where = {3: 180, 4: 240, 5: 300, 6: 0, 1: 60, 2: 120, 7: 90}
    inks = {n: ink for b, ink in BRIDGES for n in b} | dict.fromkeys(HEADS, "ink")
    beside(c, d, {n: (str(k), where[n]) for k, n in enumerate(WAY, 1)}, inks, d=0.32, size="small")
    word(c, 7.1, 4.0, PARTS)
    for k, (text, ink) in enumerate((("2 atoms: 2 and 3", COUNT), ("2 atoms: 6 and 5", MARK), ("1 atom: 7", PLUS), ("2 heads: 1 and 4", "ink"))):
        y = 3.2 - 0.62 * k
        c.segment((7.4, y), (8.1, y), color=ink, width=2.4) if k < 3 else dots_at(c, (7.75, y))
        c.text((8.4, y), rf"\strut {text}", pos="right", color=ink)
    c.label((9.8, 0.5), r"2+2+1+2=7", pos="center", color=MINUS)


def dots_at(c, p):
    c.circle(p, 0.13, n=30, fill="#1E293B", color="white", width=0.8)
