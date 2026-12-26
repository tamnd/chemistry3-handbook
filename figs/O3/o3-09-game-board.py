"""O3, Chapter 9, fig:cuh-game-board. The board with 17 counters in room A and 3 in room B."""

from _o3_09 import A_INK, B_INK, page, rooms, say, tint

from chb.figlib import FULL, figure


@figure("o3-09-game-board", size=(FULL, 2.45), kind="drawing",
        alt="The board of the game. Two rooms beside each other with an open door. 17 counters lie in room A and 3 in room B. An arrow "
            "leads from room A to an empty field outside with the rule: red 1 and white 1. An arrow leads from room B to the other empty "
            "field with the rule: red 6.")
def views(c):
    page(c, FULL, 2.45)
    x, y, w, h = 3.4, 1.35, 6.7, 3.9
    left, right, mid = rooms(c, x, y, w, h, gap=1.7, exits=0.9)
    for k in range(17):
        c.circle((x + 0.5 + 0.58 * (k % 5), y + 0.55 + 0.72 * (k // 5) + (0 if k // 5 != 3 else 0)), 0.23, n=48, fill=tint(A_INK, 0.45), color=A_INK, width=0.9)
    for k in range(3):
        c.circle((x + w / 2 + 0.9 + 0.75 * k, y + 1.2 + 0.55 * (k % 2)), 0.23, n=48, fill=tint(B_INK, 0.45), color=B_INK, width=0.9)
    say(c, x + w / 4, y + h + 0.35, "room A: 17", color=A_INK)
    say(c, x + 3 * w / 4, y + h + 0.35, "room B: 3", color=B_INK)
    say(c, x + w / 2, y - 0.35, "open door", color="mutedtext")
    for x0, name, ink in ((0.1, "out through A", A_INK), (11.05, "out through B", B_INK)):
        c.path([(x0, 1.35), (x0 + 2.25, 1.35), (x0 + 2.25, 4.1), (x0, 4.1)], closed=True, color=ink, width=1.0, dash="dashed")
        say(c, x0 + 1.12, 4.45, name, color=ink)
    c.arrow((x + 0.05, mid), (2.45, mid), color=A_INK, width=1.3)
    c.arrow((x + w - 0.05, mid), (10.95, mid), color=B_INK, width=1.3)


    def die(cx, cy, red, spots):
        r = 0.3
        c.rounded_rect(cx - r, cy - r, cx + r, cy + r, 0.07, color="#BE123C" if red else "ink", width=1.1, fill="#BE123C" if red else "white")
        at = {1: ((0, 0),), 6: tuple((u, v) for u in (-1, 1) for v in (-1, 0, 1))}[spots]
        for u, v in at:
            c.circle((cx + 0.15 * u, cy + 0.17 * v), 0.045, n=24, fill="white" if red else "ink", color=None)


    die(0.85, 0.65, True, 1)
    die(1.6, 0.65, False, 1)
    die(12.15, 0.65, True, 6)
    say(c, 2.05, 0.65, "red 1, white 1", pos="right", size="footnotesize")
    say(c, 11.7, 0.65, "red 6", pos="left", size="footnotesize")
