"""T1, Chapter 3, problem. A page with a wrong answer whose check agrees. The slip is wanted."""

from _t1 import page, tint, words

from chb.figlib import WIDE, figure

H = 2.95
DRY = 100 * (1 - 0.80)
WRONG = DRY * 1.15
assert f"{WRONG:.1f} {100 - WRONG:.1f} {DRY / 0.85:.1f}" == "23.0 77.0 23.5" and WRONG + (100 - WRONG) == 100


@figure("t1-03-problem-a-check-that-agrees", size=(WIDE, H), kind="drawing",
        alt="A page from a notebook. The task: 100 kg of grapes with 80 percent water are dried to raisins with 15 percent water. The lines: dry stuff 20 kg. Raisins 20 times 1.15 is 23.0 kg. Water that leaves 100 minus 23.0 is 77.0 kg. Check: 23.0 plus 77.0 is 100, with a tick.")
def way(c):
    page(c, WIDE, H)
    w, h = 2.54 * WIDE, 2.54 * H
    c.path([(0.15, 0.15), (w - 0.15, 0.15), (w - 0.15, h - 0.15), (0.15, h - 0.15)], closed=True, width=1.0, fill="#FFFDF5", layer=0)
    for k in range(9):
        c.segment((0.15, 6.4 - 0.75 * k), (w - 0.15, 6.4 - 0.75 * k), color=tint("#1D4ED8", 0.75), width=0.5, layer=1)
    c.segment((1.1, 0.15), (1.1, h - 0.15), color=tint("#B91C1C", 0.5), width=0.7, layer=1)
    x = 1.4
    ys = [6.4 - 0.75 * k + 0.27 for k in range(9)]
    words(c, x, ys[0], "100 kg of grapes with 80 percent water", pos="right")
    words(c, x, ys[1], "become raisins with 15 percent water.", pos="right")
    for k, a, b in ((3, "dry stuff", "20 kg"), (4, "raisins", "$20\\times 1.15=23.0$ kg"), (5, "water that leaves", "$100-23.0=77.0$ kg"), (7, "check", "$23.0+77.0=100$")):
        words(c, x, ys[k], a, pos="right")
        words(c, x + 4.0, ys[k], b.replace("$ kg", "\\ \\mathrm{kg}$"), pos="right")
    c.path([(9.6, ys[7]), (9.85, ys[7] - 0.3), (10.3, ys[7] + 0.4)], width=2.2, color="#15803D")
