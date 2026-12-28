"""T4, Chapter 9, fig:crk-check-more-propene. A check question: two knobs of a cracker with two turns each."""

from _t4_09 import GREY, figure, math, tint, words

W, H = 4.77, 2.0


@figure("t4-09-check-more-propene", size=(W, H), kind="drawing",
        alt="Two round knobs. The knob of the feed stands on ethane and can turn to A, propane, or B, naphtha. The knob of the furnace can turn to C, "
            "milder, or D, harder.")
def views(c):
    c.view(0, 2.54 * W, 0, 2.54 * H)
    for x, name, now, left, right in ((3.0, "the feed", "ethane", "A: propane", "B: naphtha"), (9.1, "the furnace", "as now", "C: milder", "D: harder")):
        y = 2.1
        c.circle((x, y), 0.85, fill=tint(GREY, 0.8), color=GREY, width=1.3)
        c.segment((x, y + 0.25), (x, y + 0.8), color="ink", width=2.2)
        words(c, x, y + 1.2, now)
        words(c, x, 0.6, name)
        for s, what in ((-1, left), (1, right)):
            pts = [(x + 1.15 * math.sin(math.radians(s * a)), y + 1.15 * math.cos(math.radians(s * a))) for a in range(42, 88, 4)]
            c.path(pts, color="accent", width=1.4, arrow="->")
            words(c, x + s * 1.75, y - 0.35, what)
