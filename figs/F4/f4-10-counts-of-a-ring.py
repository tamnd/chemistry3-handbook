"""F4, Chapter 10, fig:rin-counts. How many molecules a benzene ring gives with one, two or three groups."""

from chb.figlib import WIDE, figure

from _f4_ring import COUNT, MARK, page, tint, ways

ROWS = (("X", "one group"), ("XX", "two equal groups"), ("XY", "two different groups"), ("XXX", "three equal groups"),
        ("XXY", "two equal, one different"), ("XYZ", "three different groups"))
COUNTS = [len(ways(k)) for k, _ in ROWS]
assert COUNTS == [1, 3, 3, 3, 6, 10]


@figure("f4-10-counts-of-a-ring", size=(WIDE, 1.95), aspect="auto", kind="graph",
        alt="Bars for the number of molecules. One group: 1. Two equal groups: 3. Two different groups: 3. Three equal groups: 3. Two equal "
            "and one different: 6. Three different groups: 10.")
def counts_of_a_ring(c):
    page(c, WIDE, 1.95)
    unit = 0.46
    for k, ((kinds, words), n) in enumerate(zip(ROWS, COUNTS, strict=True)):
        y = 4.45 - 0.79 * k
        c.text((3.75, y), rf"\strut {words}", pos="left", gap=0)
        colour = COUNT if len(kinds) == 3 else MARK
        for i in range(n):
            c.polygon([(5.0 + unit * i, y - 0.24), (5.0 + unit * (i + 1), y - 0.24), (5.0 + unit * (i + 1), y + 0.24), (5.0 + unit * i, y + 0.24)],
                      fill=tint(colour, 0.7), color=colour, width=0.7)
        c.label((3.85, y), rf"\mathrm{{{kinds}}}", pos="right", gap=0, color="mutedtext")
        c.label((5.15 + unit * n, y), rf"\mathbf{{{n}}}", pos="right", gap=0, color=colour)
