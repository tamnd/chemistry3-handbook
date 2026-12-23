"""A2, Chapter 14, fig:cld-case-board. The ten ways to put three different groups on a ring of benzene, the still picture of interactive/case-board."""

from _a2 import CARBON, GREY, MASS, OUT, PROTON, RIGHT, page, tint
from _a2_14 import hexagon, words

from chb.figlib import FULL, figure

H = 2.75


@figure("a2-14-case-board", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Ten cards, each with a ring of benzene and the groups A, H and M in one of the ten ways. Three cards have the groups in 1, 2, 3, six in 1, "
            "2, 4 and one in 1, 3, 5. The first nine are struck out, each with the comb that it would show. Only 1, 3, 5 is left.")
def case_board(c):
    page(c, FULL, H)
    ink = {"A": "#C2410C", "H": PROTON, "M": CARBON}
    ways = [((0, 1, 2), p) for p in ("AHM", "HAM", "AMH")] + [((0, 1, 3), p) for p in ("AHM", "HAM", "AMH", "MAH", "HMA", "MHA")] + [((0, 2, 4), "AHM")]
    assert len(ways) == 10
    for k, (places, letters) in enumerate(ways):
        x, y = 1.35 + 2.69 * (k % 5), 5.25 - 2.5 * (k // 5)
        last = k == 9
        c.rounded_rect(x - 1.27, y - 1.2, x + 1.27, y + 1.2, 0.08, color=RIGHT if last else GREY, width=1.8 if last else 0.7, fill=tint(RIGHT, 0.86) if last else tint(OUT, 0.86))
        hexagon(c, x, y + 0.2, 0.42, {p: (q, ink[q] if last else GREY) for p, q in zip(places, letters, strict=True)}, "ink" if last else GREY)
        words(c, x, y - 0.95, "no step of 8 Hz" if last else "7 to 9 Hz twice" if k < 3 else "7 to 9 Hz once", RIGHT if last else "mutedtext")
        if not last:
            c.segment((x - 1.27, y - 0.72), (x + 1.27, y + 1.2), color=OUT, width=1.2)
    for x, letter, say in ((1.2, "A", "CH$_3$CO-O-"), (5.4, "H", "HO-"), (8.4, "M", "CH$_3$-")):
        c.circle((x, 0.62), 0.17, color=ink[letter], fill=tint(ink[letter], 0.8), width=0.8)
        c.text((x, 0.62), r"\scriptsize " + letter, color=ink[letter])
        words(c, x + 0.3, 0.62, say, pos="right")
    words(c, 11.7, 0.62, "ten, and one is left", MASS)
