"""F4, Chapter 2, fig:sym-telephone. The sounds C, O, C, O, three and the four ways to cut them into symbols of elements."""

from _f4_signs import COUNT, MARK, NAME, PLUS, STRUT, page, tag

from chb.figlib import FULL, figure


def ways(sound):
    """All ways to cut a word into symbols of elements, each symbol with one letter or two."""
    if not sound:
        return [[]]
    return [[s] + rest for n in (2, 1) if len(sound) >= n and (s := sound[:n].capitalize()) in NAME for rest in ways(sound[n:])]


WAYS = sorted(ways("COCO"), key=lambda w: (w != ["Co", "C", "O"], len(w), w))
assert WAYS == [["Co", "C", "O"], ["Co", "Co"], ["C", "O", "Co"], ["C", "O", "C", "O"]]
SAYS = (("1 cobalt, 1 carbon,", "3 oxygen"), ("4 cobalt", ""), ("1 carbon, 1 oxygen,", "3 cobalt"), ("2 carbon, 4 oxygen", ""))


@figure("f4-02-telephone-readings", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Above, five sounds in a row: C, O, C, O, three. Below, four cards with the ways to cut them. Co, C and O3: cobalt, carbon and "
            "three oxygen, marked as the one that is meant. Co and Co3: four cobalt. C, O and Co3: carbon, oxygen and three cobalt. C, O, C "
            "and O3: two carbon and four oxygen.")
def telephone_readings(c):
    page(c, FULL, 2.05)
    for k, s in enumerate(("C", "O", "C", "O", "three")):
        c.text((4.3 + 1.22 * k, 4.72), STRUT + "``" + s + "''", color=COUNT)
    c.path([(3.6, 4.35), (3.6, 5.1), (9.95, 5.1), (9.95, 4.35), (7.0, 4.35), (6.73, 4.0), (6.46, 4.35)], color=COUNT, width=1.2, closed=True)
    for k, (way, (one, two)) in enumerate(zip(WAYS, SAYS, strict=True)):
        x = 1.68 + 3.367 * k
        c.rounded_rect(x - 1.6, 0.1, x + 1.6, 3.75, 0.12, color=MARK if k == 0 else "light", width=1.6 if k == 0 else 0.8)
        w = [0.62 if len(s) == 1 else 0.8 for s in way]
        w[-1] += 0.14
        u = x - sum(w) / 2
        for i, s in enumerate(way):
            u = tag(c, u, 2.45, rf"\mathrm{{{s}{'_3' if i == len(way) - 1 else ''}}}", w[i], PLUS if len(s) == 2 else None, math=True, h=0.72)
        c.text((x, 1.8), STRUT + one)
        c.text((x, 1.3), STRUT + two)
        if k == 0:
            c.text((x, 0.55), STRUT + "this was meant", color=MARK)
