"""E3, Chapter 11, fig:hur-error-freezing. The wrong picture and the right one."""

from _e3_11 import COLD, FULL, GUARD, HEAT, LIVE, WATER, WRONG, cross, figure, hook, page, panel, rod, tint, words


def crystal(c, x, y, r=0.62):
    """A piece of ice."""
    c.polygon([(x - r, y - 0.25), (x - 0.5 * r, y + 0.75 * r), (x + 0.45 * r, y + 0.85 * r), (x + r, y + 0.1), (x + 0.6 * r, y - 0.75 * r), (x - 0.5 * r, y - 0.8 * r)], fill=tint(WATER, 0.85), color=WATER, width=1.0)


@figure("e3-11-error-freezing-kills", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two panels. Left, with a red cross: between pieces of ice all cells are grey and crossed out. Right, with a green hook: "
            "between the ice the cells rest, one of them is dead, and after an arrow with the word warm there are many living cells.")
def freezing(c):
    page(c, FULL, 2.55)
    panel(c, 0.15, 0.95, 4.9, 5.6, WRONG)
    panel(c, 5.35, 0.95, 13.3, 5.6, GUARD)
    cross(c, 0.6, 6.05, 0.2)
    words(c, 0.95, 6.05, "the ice has killed them", pos="right")
    hook(c, 5.75, 6.05)
    words(c, 6.15, 6.05, "the ice has stopped them", pos="right")
    places = ((1.5, 3.4, 20), (3.4, 3.15, -30), (2.45, 4.0, 80), (2.6, 2.2, 5), (0.75, 2.3, 60), (4.3, 4.4, 70))
    for dx, state in ((0.0, "dead"), (5.35, "rest")):
        for x, y in ((1.35, 4.5), (3.45, 4.35), (1.6, 2.0), (3.85, 1.95), (2.55, 3.05)):
            crystal(c, x + dx, y, 0.55)
        for k, (x, y, a) in enumerate(places):
            rod(c, x + dx, y, 0.46, 0.11, a, LIVE, "dead" if state == "dead" or k == 4 else "rest")
    c.arrow((10.15, 3.2), (11.05, 3.2), color=HEAT, width=2.0)
    words(c, 10.6, 3.6, "warm", color=HEAT)
    for x, y, a in ((11.5, 4.6, 20), (12.2, 4.9, -30), (12.8, 4.4, 70), (11.6, 3.7, -50), (12.3, 3.9, 10), (12.75, 3.2, -20), (11.9, 2.9, 40), (11.55, 2.2, -15), (12.4, 2.3, 65), (12.8, 1.7, 0), (11.9, 1.5, 25), (11.6, 5.15, -10)):
        rod(c, x, y, 0.46, 0.11, a)
    words(c, 2.5, 0.5, "frozen", color=COLD)
    words(c, 7.7, 0.5, "frozen", color=COLD)
    words(c, 12.15, 0.5, "thawed", color=HEAT)
