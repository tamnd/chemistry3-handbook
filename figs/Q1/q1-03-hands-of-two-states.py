"""Q1, Chapter 3, fig:ope-hands-of-two-states. The hands of levels 1 and 2 of a box of 1 nm at five moments of one swing."""

from _q1_03 import E1, E2, FULL, GREY, HBAR, INK, KINETIC, REAL, SWING, hand, math, np, page, text

from chb.figlib import figure

H = 2.05
R = 1.05
ONE, TWO = (math.degrees(e * SWING / HBAR) for e in (E1, E2))      # the angles after one swing
assert abs(ONE - 120) < 1e-3 and abs(TWO - 480) < 1e-3


@figure("q1-03-hands-of-two-states", size=(FULL, H), kind="drawing",
        alt="Five clocks, each with two hands, which turn with the clock. At the start both hands point to the right. Then the fast hand of level 2 is a quarter turn ahead of the slow hand of level 1, then half a turn, three "
            "quarters, and at 3.67 fs both hands point down to the left together.")
def hands(c):
    page(c, FULL, H)
    for i in range(5):
        x, y, part = 1.36 + 2.685 * i, 2.75, i / 4
        slow, fast = -ONE * part, -TWO * part
        text(c, x, 4.65, f"{part * SWING:.2f} fs" if i else "start", INK)
        hand(c, x, y, R, slow, color=REAL, width=1.8)
        hand(c, x, y, 0.72 * R if i in (0, 4) else R, fast, color=KINETIC, width=1.8, ring=False)
        if 0 < i < 4:
            r = 0.36 * R
            pts = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in np.linspace(slow, fast, 60)]
            c.path(pts, color=GREY, width=0.9)
        text(c, x, 1.25, ("together", r"$\frac14$ turn ahead", r"$\frac12$ turn ahead", r"$\frac34$ turn ahead", "together")[i], INK)
    text(c, 3.7, 0.4, "green: level 1, slow", REAL)
    text(c, 9.6, 0.4, "red: level 2, four times as fast", KINETIC)
