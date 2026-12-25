"""F7, Chapter 7, fig:apt-by-looking. The set 12, 0, 2 taken apart by looking."""

from _f7_07 import ROWS, WRONG, apart, page, row, three

from chb.figlib import FULL, figure


@figure("f7-07-by-looking-first", size=(FULL, 2.1), kind="drawing",
        alt="Three steps. The list 12, 0, 2 with four times the row E, 8, minus 4, 0, below it: the rest is 4, 4, 2. From this once A2, 1, 1, minus 1, is taken: the rest is 3, 3, 3. This is three times A1.")
def looking(c):
    page(c, FULL, 2.1)
    rest = (12, 0, 2)
    steps = [("E", 4), ("A2", 1)]
    assert [int(n) for n in apart("C3v", rest)] == [3, 1, 4]
    x = 1.35
    for k, (r, many) in enumerate(steps):
        part = tuple(many * v for v in ROWS["C3v"][r])
        after = tuple(a - b for a, b in zip(rest, part, strict=True))
        three(c, x, 4.3, rest, size="large")
        three(c, x, 3.55, part, heads=False, size="large", side="-" + (str(many) if many > 1 else "") + row(r), color=WRONG)
        c.segment((x - 0.1, 2.85), (x + 2.95, 2.85), width=0.9)
        three(c, x, 2.65, after, heads=False, size="large")
        if k == 0:
            c.path([(x + 0.95, 3.6), (x + 1.9, 3.6), (x + 1.9, 2.95), (x + 0.95, 2.95)], closed=True, color=WRONG, width=1.3)
        else:
            c.path([(x + 1.9, 3.6), (x + 2.85, 3.6), (x + 2.85, 2.95), (x + 1.9, 2.95)], closed=True, color=WRONG, width=1.3)
        c.arrow((x + 3.0, 2.35), (x + 3.55, 2.35), color="muted", width=1.2)
        rest, x = after, x + 4.75
    assert rest == (3, 3, 3)
    c.label((x - 0.95, 2.35), "3" + row("A1"), pos="right", gap=0, size="large")
    c.text((2.77, 1.2), "the turns ask for E", size="small")
    c.text((7.52, 1.2), "a minus for the mirrors", size="small")
    c.text((x - 0.4, 1.2), "the rest", size="small")
