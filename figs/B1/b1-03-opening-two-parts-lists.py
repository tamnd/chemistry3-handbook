"""B1, Chapter 3, fig:ami-opening. The parts of silk fibroin and of lysozyme, counted, without the names of the parts."""

from _b1 import GROUPS, STRUT, page, tint
from _b1_03 import bar

from chb.figlib import FULL, figure

# Counted from the sequences: UniProt P05790, all 5263 letters, and P00698, letters 19 to 147
SILK = {"A": 1593, "C": 5, "D": 25, "E": 30, "F": 29, "G": 2415, "H": 5, "I": 13, "K": 12, "L": 7, "M": 4, "N": 20, "P": 14, "Q": 10, "R": 14,
        "S": 635, "T": 47, "V": 97, "W": 11, "Y": 277}
EGG = ("KVFGRCELAAAMKRHGLDNYRGYSLGNWVCAAKFESNFNTQATNRNTDGSTDYGILQINSRWWCNDGRTPGSRNLCNIPCSALLSSDITASVNCAKKIVSDGNGMNAWVAWRNRCKGTDVQAWIRGCRL")
HIGH = 4.2 / 50                                            # cm for one percent


@figure("b1-03-opening-two-parts-lists", size=(FULL, 3.4), kind="graph",
        alt="Two bar graphs, list 1 and list 2, each with twenty bars from large to small and without names. In list 1 the first bars are 46, 30 and "
            "12 percent, and most of the others are near zero. In list 2 no bar is over 11 percent. Below each graph are 129 small circles. In "
            "list 1 two of them carry a charge, in list 2 twenty-six do, 17 with a plus and 9 with a minus.")
def draw(c):
    page(c, FULL, 3.4)
    egg = {a: EGG.count(a) for a in SILK}
    assert sum(SILK.values()) == 5263 and len(EGG) == sum(egg.values()) == 129
    plus, minus = sum(a in "KR" for a in EGG), sum(a in "DE" for a in EGG)
    few = 129 * sum(SILK[a] for a in "DEKR") / 5263
    assert (plus, minus, round(few)) == (17, 9, 2)
    marks = {1: {43: "minus", 86: "plus"}, 2: {k: "plus" if a in "KR" else "minus" for k, a in enumerate(EGG) if a in "KRDE"}}
    for k, (counts, x) in enumerate(((SILK, 1.1), (egg, 7.7)), 1):
        y = 3.35
        total = sum(counts.values())
        for t in (0, 10, 20, 30, 40, 50):
            c.segment((x, y + t * HIGH), (x + 5.5, y + t * HIGH), color="light" if t else "ink", width=0.6 if t else 1.0)
            if k == 1:
                c.text((x, y + t * HIGH), str(t), pos="left", gap=3)
        for j, n in enumerate(sorted(counts.values(), reverse=True)):
            bar(c, x + 0.1 + 0.27 * j, y, 0.2, 100 * n / total * HIGH, "ink", tint("ink", 0.55), 0.6)
        c.text((x + 5.4, y + 45 * HIGH), STRUT + f"list {k}", pos="left", gap=0)
        for j in range(129):
            p = (x + 0.12 + 0.2425 * (j % 22), 2.75 - 0.36 * (j // 22))
            kind = marks[k].get(j)
            c.circle(p, 0.1, n=24, fill=tint(GROUPS[kind], 0.5) if kind else "white", color=GROUPS[kind] if kind else "muted", width=0.9 if kind else 0.6)
            if kind:
                c.segment((p[0] - 0.055, p[1]), (p[0] + 0.055, p[1]), color=GROUPS[kind], width=1.0)
                if kind == "plus":
                    c.segment((p[0], p[1] - 0.055), (p[0], p[1] + 0.055), color=GROUPS[kind], width=1.0)
    c.text((1.1, 8.0), STRUT + "percent of all parts", pos="right", color="mutedtext", gap=0)
    c.text((0.9, 0.4), STRUT + r"2 of 129 parts with a charge", pos="right", color="mutedtext", gap=4)
    c.text((7.5, 0.4), STRUT + r"26 of 129 parts with a charge", pos="right", color="mutedtext", gap=4)
