"""O2, Chapter 1, fig:mov-slider. Three of the eight pairs of neighbours with their bars. interactive/readiness-slider shows one at a time."""

from _o2 import OUT, page, tint
from _o2_01 import acyl, say

from chb.figlib import FULL, figure

H = 2.2
COLOURS = ("#6B7280", "#1D4ED8", OUT)
# crowd, push and pull as a rank from 0 to 3: our judgement in Section 1.5. The same list is in interactive/readiness-slider
RANKS = {"H, H": (0, 0, 0), "CH3, H": (1, 0.5, 0), "CH3, CH3": (2, 1, 0), "CH3, OCH3": (2, 2, 1.5), "CH3, NH2": (2, 2.5, 1), "CH3, SCH3": (2, 1.5, 1), "CH3, Cl": (2, 0.5, 3), "CH3, O-": (2, 3, 0.5)}
SHOWN = (("H, H", ("H", "C"), "H"), ("CH3, CH3", ("CH_3", "C"), "CH_3"), ("CH3, NH2", ("NH_2", "N"), "CH_3"))


@figure("o2-01-readiness-slider", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three groups C=O, each with three bars from 0 to 3. With two H atoms all bars are zero. With two CH3 groups crowd is 2, push is 1 and pull is 0. With CH3 and NH2 crowd is 2, push is 2.5 and pull is 1.")
def slider(c):
    page(c, FULL, H)
    for k, (key, right, left) in enumerate(SHOWN):
        x = 0.05 + 4.5 * k
        c.rounded_rect(x, 0.05, x + 4.35, 5.5, 0.12, color="light", width=0.8, fill="white")
        acyl(c, x + 2.2, 4.1, right=right, left=left, bond=0.75)
        for j, (name, value, ink) in enumerate(zip(("crowd", "push", "pull"), RANKS[key], COLOURS, strict=True)):
            y = 2.65 - 0.72 * j
            say(c, x + 0.25, y, name, pos="right")
            c.rounded_rect(x + 1.35, y - 0.16, x + 3.75, y + 0.16, 0.05, color="light", width=0.7, fill="white")
            if value:
                c.rounded_rect(x + 1.35, y - 0.16, x + 1.35 + 0.8 * value, y + 0.16, 0.05, color=ink, width=0.7, fill=tint(ink, 0.35))
            say(c, x + 3.83, y, f"{value:g}", pos="right")
        for v in range(4):
            c.segment((x + 1.35 + 0.8 * v, 0.72), (x + 1.35 + 0.8 * v, 0.8), color="ink", width=0.7)
            say(c, x + 1.35 + 0.8 * v, 0.42, str(v), "mutedtext")
