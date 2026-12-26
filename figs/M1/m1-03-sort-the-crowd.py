"""M1, Chapter 3, fig:avg-sort. Chains of three lengths in a column, by lot. The still picture of sort-the-crowd, after 45 steps."""

from _m1_03 import FULL, GEL, GREY, MASS, NUM, THREE, bold, figure, page, rect, say, says, tint

LONG, STEPS = 30, 45                                    # places in the column, steps of the still picture
SORTS = [("large", MASS, 0.90), ("middle", THREE, 0.62), ("small", NUM, 0.42)]      # the chance of each to go on at a step


def run(steps):
    """The step at which each chain has left (or None), and where it stands. The numbers of the lot are those of the first run of the moving figure."""
    x, out = 1007, []
    for _ in range(5):
        x = x * 16807 % 2147483647
    for name, _, go in SORTS:
        for _ in range(12):
            at, left = 0, None
            for s in range(1, 111):
                x = x * 16807 % 2147483647
                if s <= steps and left is None and x / 2147483647 < go:
                    at += 1
                    if at == LONG:
                        left = s
            out.append((name, at, left))
    return out


WAY = run(STEPS)
OUT = {n: sum(1 for m, _, left in WAY if m == n and left) for n, _, _ in SORTS}


@figure("m1-03-sort-the-crowd", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="A lying column with 36 dots in three groups of rows, after 45 steps. All twelve large chains have left at the right end. Some of the middle ones have left. The small ones are spread over the middle of the column. Below is a graph of how many left in "
            "each ten steps.")
def crowd(c):
    page(c, FULL, 2.8)
    x0, x1, top = 1.6, 11.6, 5.95
    rect(c, x0, 3.05, x1, top, GREY, tint(GEL, 0.6), 1.0)
    say(c, x0, 6.3, "start", pos="right", color=GREY)
    say(c, x1, 6.3, "end of the column", pos="left", color=GREY)
    say(c, 11.85, 6.3, "outside", pos="right", color=GREY)
    for k, (name, ink, _) in enumerate(SORTS):
        y = top - 0.48 - 0.96 * k
        say(c, 1.45, y, bold(name), pos="left", color=ink)
        mine = [w for w in WAY if w[0] == name]
        for j, (_, at, left) in enumerate(mine):
            if left is None:
                c.circle((x0 + 0.15 + (x1 - x0 - 0.3) * at / LONG, y + 0.33 - 0.06 * j), (0.15, 0.115, 0.085)[k], n=18, color=ink, fill=tint(ink, 0.35), width=0.8)
        say(c, 11.85, y, bold(f"{OUT[name]} of 12"), pos="right", color=ink)
    # the paper of the detector
    y0 = 0.95
    c.segment((x0, y0), (x1, y0), color=GREY, width=1.1)
    for s in range(0, 111, 10):
        a = x0 + (x1 - x0) * s / 110
        c.segment((a, y0 - 0.08), (a, y0), color=GREY, width=0.9)
        if s % 20 == 0:
            say(c, a, y0 - 0.33, str(s), color=GREY)
        h = 0
        for name, ink, _ in SORTS:
            n = sum(1 for m, _, left in WAY if m == name and left and s < left <= s + 10)
            if n:
                rect(c, a, y0 + 0.135 * h, a + (x1 - x0) / 11, y0 + 0.135 * (h + n), ink, tint(ink, 0.6), 0.9)
                h += n
    say(c, x1, 0.2, "the step at which they leave", pos="left", color=GREY)
    says(c, 13.35, 0.2, "simulated")
    say(c, x1, 2.35, f"after {STEPS} steps", pos="left")
