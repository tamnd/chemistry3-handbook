"""A2, Chapter 1, fig:clu-strike-table. The nine suspects of bottle A and the four clues, with a cross where a clue strikes a suspect out."""

from _a2 import GREY, OUT, RIGHT, cross, hook, page, sign, tint
from _a2_01 import CLUES, NINE, lines, small, words

from chb.figlib import FULL, figure

H = 2.6
WORDS = (("two carbon", "lines"), ("C=O band",), ("no wide", "OH band"), ("one proton", "line"))
SAID = {n: sum(n in out for _, _, out in CLUES) for n in NINE}
assert SAID == {1: 2, 2: 0, 3: 4, 4: 4, 5: 4, 6: 3, 7: 3, 8: 2, 9: 3}


@figure("a2-01-strike-out-table", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with nine columns for the suspects and four rows for the clues. Two carbon lines: crosses at 1, 3, 4, 5, 6, 9. C=O band: crosses at 3 to 9. No wide OH band: "
            "crosses at 3, 4, 5, 7. One proton line: crosses at all but 2. Only the column of number 2, propanone, has no cross.")
def table(c):
    page(c, FULL, H)
    left, step = 2.5, 1.2
    for n in NINE:
        x = left + step * (n - 0.5)
        stay = SAID[n] == 0
        c.rounded_rect(x - step / 2 + 0.04, 0.1, x + step / 2 - 0.04, 6.45, 0.08, color=RIGHT if stay else GREY, width=1.6 if stay else 0.5,
                       fill=tint(RIGHT, 0.85) if stay else tint(OUT, 0.88))
        words(c, x, 6.12, str(n), "ink" if stay else "mutedtext")
        small(c, n, x, 5.2, 1.11, color=None if stay else "muted")
    for k, ((who, _, out), t) in enumerate(zip(CLUES, WORDS, strict=True)):
        y = 3.95 - 0.95 * k
        c.segment((0.1, y + 0.47), (13.36, y + 0.47), color="muted", width=0.5)
        sign(c, who, 0.32, y, 0.18)
        lines(c, 0.62, y + 0.19 * (len(t) - 1), t, pos="right", step=0.38)
        for n in out:
            cross(c, left + step * (n - 0.5), y, 0.15)
    c.segment((0.1, 0.62), (13.36, 0.62), color="muted", width=0.5)
    words(c, 0.7, 0.35, "crosses", "mutedtext", pos="right")
    for n, k in SAID.items():
        x = left + step * (n - 0.5)
        if k:
            words(c, x, 0.35, str(k), "mutedtext")
        else:
            hook(c, x, 0.36, 0.15)
