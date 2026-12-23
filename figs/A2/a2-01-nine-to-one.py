"""A2, Chapter 1, fig:clu-nine-to-one. The wall before the first clue, after one clue and after two, the still picture of interactive/nine-to-one."""

from _a2 import GREY, OUT, RIGHT, WITNESS, page, sign, tint
from _a2_01 import CLUES, NINE, small, words

from chb.figlib import FULL, figure

H = 2.35


@figure("a2-01-nine-to-one", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three small walls with the nine numbered suspects. On the first all nine are here. After the clue of two carbon lines 2, 7 and 8 stay and the others are grey. After the "
            "C=O band only number 2, propanone, stays.")
def nine_to_one(c):
    page(c, FULL, H)
    gone, w, h = set(), 1.3, 1.32
    for k in range(3):
        x0 = 0.1 + 4.7 * k
        if k:
            who, t, out = CLUES[k - 1]
            gone |= out
            c.arrow((x0 - 0.7, 2.6), (x0 - 0.1, 2.6), color=WITNESS[who], width=1.4)
            sign(c, who, x0 - 0.4, 3.1, 0.2)
            words(c, x0 + 1.95, 5.55, t, WITNESS[who])
        else:
            words(c, x0 + 1.95, 5.55, "before the first clue", "mutedtext")
        for n in NINE:
            x, y = x0 + w * ((n - 1) % 3 + 0.5), 4.45 - h * ((n - 1) // 3)
            out = n in gone
            last = not out and len(NINE) - len(gone) == 1
            c.rounded_rect(x - w / 2 + 0.04, y - h / 2 + 0.04, x + w / 2 - 0.04, y + h / 2 - 0.04, 0.06, color=OUT if out else RIGHT if last else GREY, width=1.8 if last else 0.6,
                           fill=tint(OUT, 0.8) if out else tint(RIGHT, 0.85) if last else "white")
            words(c, x - 0.45, y + 0.4, str(n), "mutedtext")
            small(c, n, x, y - 0.14, 1.13, color="muted" if out else None)
        left = 9 - len(gone)
        assert left == (9, 3, 1)[k]
        words(c, x0 + 1.95, 0.6, f"{left} left")
