"""F7, Chapter 12, fig:brk-row. From one d electron to ten: no effect, a weak one or a strong one."""

from _f7_12 import DARK, GREY, MIRROR, TURN, WRONG, page, small_row, square

from chb.figlib import FULL, boxes, figure

WORD = {0: ("none", "white", "mutedtext"), 1: ("weak", "#FEF3C7", "#92400E"), 2: ("strong", "#FECDD3", WRONG)}


def fill(n, gap):
    """The electrons in the three lower and the two upper places. A large gap fills the lower shelf first."""
    order = [0, 1, 2, 0, 1, 2, 3, 4, 3, 4] if gap else [0, 1, 2, 3, 4, 0, 1, 2, 3, 4]
    return [order[:n].count(k) for k in range(5)]


def effect(places):
    if len(set(places[3:])) > 1:
        return 2
    return 1 if len(set(places[:3])) > 1 else 0


@figure("f7-12-fillings-in-a-row", size=(FULL, 3.0), kind="drawing",
        alt="Ten columns from d1 to d10 with the electrons in the lower shelf of three and the upper shelf of two places. With many single electrons the effect is weak, weak, none, strong, none, weak, weak, none, strong, none. A second line for paired electrons has from d4 to d7: weak, weak, none, strong.")
def row(c):
    page(c, FULL, 3.0)
    x0, w = 1.75, 1.17
    c.label((1.55, 5.75), small_row("Eg"), pos="left", gap=0, size="small", color=MIRROR)
    c.label((1.55, 4.3), small_row("T2g"), pos="left", gap=0, size="small", color=TURN)
    for y, a, b in ((2.45, "many", "single"), (1.0, "paired", "")):
        for k, word in enumerate((a, b)):
            c.text((0.1, y + (0.2 - 0.4 * k if b else 0)), word, pos="right", gap=0, size="small", tick=True)
    got = {}
    for n in range(1, 11):
        x = x0 + (n - 0.5) * w
        c.label((x, 7.05), rf"\mathrm{{d}}^{{{n}}}", pos="center")
        places = fill(n, False)
        for k, e in enumerate(places):
            a = x + (0.34 * (k - 1) if k < 3 else 0.34 * (k - 3.5))
            y = 4.3 if k < 3 else 5.75
            c.segment((a - 0.14, y), (a + 0.14, y), color=TURN if k < 3 else MIRROR, width=1.8)
            if e:
                boxes.spin(c, a, y, "ud"[:e], height=0.62, color=DARK)
        for y, gap in ((2.45, False), (1.0, True)):
            if gap and n not in (4, 5, 6, 7):
                continue
            s = effect(fill(n, gap))
            got[n, gap] = s
            word, color, ink = WORD[s]
            square(c, (x - 0.52, y - 0.42), (x + 0.52, y + 0.42), color=GREY, fill=color, width=0.8)
            c.text((x, y), word, size="small", color=ink, tick=True)
    assert [got[n, False] for n in range(1, 11)] == [1, 1, 0, 2, 0, 1, 1, 0, 2, 0] and [got[n, True] for n in (4, 5, 6, 7)] == [1, 1, 0, 2]
