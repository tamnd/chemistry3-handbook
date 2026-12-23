"""Q1, Chapter 9, fig:nud-error-destroys. Wrong: round until it breaks. Right: a lean that grows with the field and goes back."""

from _q1_09 import FIELD, FULL, GAIN, INK, KINETIC, SQUARE, W, lean, math, page, text, tint

from chb.figlib import figure

H = 3.3
STEPS = (0, 1, 2, 3, 0)


@figure("q1-09-error-disturbance-destroys", size=(FULL, H), kind="particles",
        alt="Two rows of five atoms, with the field above: none, weak, stronger, still stronger, none. The upper row has a red frame and is crossed out: the first three atoms are round, the last two are broken into pieces. The lower row has a green frame: the cloud leans more with each step of the field, and in the last picture it is round again.")
def destroys(c):
    page(c, FULL, H)
    xs = [2.7 + 2.3 * k for k in range(5)]
    for x, s in zip(xs, STEPS):
        if s:
            c.arrow((x - 0.25 * s, 7.75), (x + 0.25 * s, 7.75), color=FIELD, width=0.8 + 0.4 * s)
        else:
            text(c, x, 7.75, "no field")
    for y0, y1, col, words in ((4.05, 7.25, KINETIC, "not this"), (0.45, 3.65, GAIN, "but this")):
        c.rounded_rect(0.15, y0, W - 0.15, y1, 0.2, color=col, width=1.3)
        text(c, 0.3, y1 - 0.35, words, col, "right", gap=0)
    for k, (x, s) in enumerate(zip(xs, STEPS)):
        if k < 3:
            lean(c, x, 5.55, 0.8, 0, 0, charge=False)
        else:
            for a in range(0, 360, 60):
                mid = (x + 0.32 * math.cos(math.radians(a + 30)), 5.55 + 0.32 * math.sin(math.radians(a + 30)))
                c.path([mid, *[(mid[0] + 0.62 * math.cos(math.radians(t)), mid[1] + 0.62 * math.sin(math.radians(t))) for t in range(a, a + 61, 10)]], closed=True, color=SQUARE, width=0.6, fill=tint(SQUARE, 0.75))
            c.circle((x, 5.55), 0.075, n=24, color=None, fill=INK)
        lean(c, x, 1.95, 0.8, -0.11 * s, 0, charge=False)
    c.segment((1.75, 4.35), (W - 0.45, 6.95), color=KINETIC, width=1.6)
