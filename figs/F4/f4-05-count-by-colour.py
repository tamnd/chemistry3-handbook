"""F4, Chapter 5, fig:ske-count-hidden. The hidden hydrogens of caffeine, corner by corner. The moving twin counts step by step."""

from _f4_skel import COUNT, HIDDEN, hidden, page, skeleton

from chb.figlib import WIDE, figure, molecules

COLOURS = "real"
CAFFEINE = molecules.structure("structures/caffeine.yaml")
H = hidden(CAFFEINE)
MANY = {n: list(H.values()).count(n) for n in (3, 1, 0)}
assert MANY == {3: 3, 1: 1, 0: 4} and sum(H.values()) == 10


@figure("f4-05-count-by-colour", size=(WIDE, 2.3), aspect="auto", kind="structure",
        alt="The skeleton of caffeine with a disc on each carbon. The number in the disc is the count of its hidden hydrogens. The "
            "three ends have a 3, one corner of the small ring has a 1, and the four other corners have a 0. Beside it the sum: "
            "3 times 3, 1 times 1 and 4 times 0 is 10.")
def count_by_colour(c):
    page(c, WIDE, 2.3)
    d = skeleton(c, CAFFEINE, (2.9, 2.95), bond=1.15)
    for n, h in H.items():
        c.circle(d.atom(n), 0.21, n=40, fill=HIDDEN[h], color="white", width=1.2)
        c.text(d.atom(n), str(h), color="white")
    for y, (h, k) in zip((4.6, 3.75, 2.9), MANY.items(), strict=True):
        c.circle((6.6, y), 0.21, n=40, fill=HIDDEN[h], color="white", width=1.2)
        c.text((6.6, y), str(h), color="white")
        c.text((7.0, y), rf"\strut {k} {'corner' if k == 1 else 'ends' if h == 3 else 'corners'}", pos="right", gap=0)
        c.label((10.3, y), rf"{k}\times {h}={k * h}", pos="left", gap=0)
    c.segment((8.9, 2.5), (10.35, 2.5), width=0.8)
    c.label((10.3, 2.1), r"10", pos="left", gap=0, color=COUNT)
    c.text((6.4, 2.1), r"\strut hidden hydrogens", pos="right", gap=0, color=COUNT)
    c.label((8.3, 1.0), r"\mathrm{C_8H_{10}N_4O_2}", pos="center")
