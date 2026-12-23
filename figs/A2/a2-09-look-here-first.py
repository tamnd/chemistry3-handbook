"""A2, Chapter 9, fig:exh-look-first. Ethanol among heavy water, now and a moment later."""

from _a2_09 import FULL, balls, figure, frame, page

PLACES = ((1.05, 4.75, 10), (3.1, 4.85, -20), (5.15, 4.6, 35), (5.15, 2.85, -10), (1.05, 0.95, -15), (3.1, 0.85, 25), (5.1, 1.0, 0))


@figure("a2-09-look-here-first", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="Two boxes with the same eight molecules. Left, now: one ethanol with six white H, one of them on its oxygen atom, among seven molecules of heavy "
            "water with grey D. Right, a moment later: the ethanol has a grey D on its oxygen atom, and one molecule of water has one white H and one D.")
def look(c):
    page(c, FULL, 2.45)
    for k, head in enumerate(("now", "a moment later")):
        x0 = 0.1 + 6.95 * k
        frame(c, x0, 0.1, x0 + 6.3, 5.6, head)
        balls(c, "ethanol", x0 + 2.0, 2.85, last="HD"[k])
        for i, (x, y, turn) in enumerate(PLACES):
            balls(c, "water", x0 + x, y, turn=turn, both=("H", "D") if k and i == 3 else ("D", "D"))
