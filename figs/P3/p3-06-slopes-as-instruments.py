"""P3, Chapter 6, fig:gib-slopes-as-instruments. What the four slopes give."""

from _p3_06 import BIG, ENTROPY, FREE, HEAT, STOCK, WORK, page, say, tint

from chb.figlib import FULL, figure

H = 2.6
ROWS = (("G", "T", "p", "-S", "minus the entropy", ENTROPY), ("G", "p", "T", "V", "the volume", STOCK),
        ("A", "T", "V", "-S", "minus the entropy", ENTROPY), ("A", "V", "T", "-p", "minus the pressure", WORK))


@figure("p3-06-slopes-as-instruments", size=(FULL, H), kind="drawing",
        alt="A table with four rows and small sketches of a line with a tangent. G, turn T, hold p: minus the entropy. G, turn p, hold T: the volume. A, turn T, hold V: minus the entropy. A, turn V, hold T: minus the "
            "pressure.")
def rows(c):
    page(c, FULL, H)
    xs = (0.9, 3.3, 5.6, 8.3)
    for x, t in zip(xs, ("energy", "turn", "hold", "the slope"), strict=True):
        say(c, x, 6.05, t, "mutedtext")
    say(c, 9.7, 6.05, "you get", "mutedtext", "right", gap=0)
    c.segment((0, 5.6), (BIG, 5.6), color=STOCK, width=0.9)
    for k, (e, turn, hold, out, words, col) in enumerate(ROWS):
        y = 4.9 - 1.3 * k
        c.circle((xs[0], y), 0.4, color=FREE, fill=tint(FREE, 0.8), width=1.0)
        say(c, xs[0], y, f"${e}$", FREE)
        c.circle((xs[1], y), 0.4, color=HEAT, fill="white", width=1.2)
        c.arrow((xs[1] + 0.55, y - 0.25), (xs[1] + 0.55, y + 0.3), color=HEAT, width=1.0)
        say(c, xs[1], y, f"${turn}$", HEAT)
        c.rounded_rect(xs[2] - 0.38, y - 0.38, xs[2] + 0.38, y + 0.38, 0.05, color=STOCK, fill=tint(STOCK, 0.8), width=1.2)
        say(c, xs[2], y, f"${hold}$")
        up = 1 if out == "V" else -1
        c.path([(xs[3] - 0.65 + 0.13 * i, y + up * (-0.4 + 0.8 * (i / 10) ** (0.75 if up > 0 or out == "-p" else 1.35))) for i in range(11)], color="ink", width=1.4)
        say(c, 9.7, y, f"${out}$", col, "right", gap=0, size="large")
        say(c, 10.5, y, words, col, "right", gap=0)
