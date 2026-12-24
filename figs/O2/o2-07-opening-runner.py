"""O2, Chapter 7, fig:ald-opening. A runner who gets his breath back, and the balls of the question: one piece of six and two pieces of three."""

from _o2_07 import FULL, figure, np, page, say, tint

H = 2.5
SKIN, SHIRT, SHORTS = "#C79A78", "#7A9CC6", "#374151"


@figure("o2-07-opening-runner", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left, a runner stands bent over with his hands on his knees. Right, a row of six grey balls joined by lines stands above two rows of three balls each. An arrow with the word muscle goes down from the long row to the short ones, and an arrow with the word liver goes up again.")
def opening(c):
    page(c, FULL, H)
    c.segment((0.3, 0.45), (5.2, 0.45), color="muted", width=1.0)
    limb(c, [(2.0, 3.35), (2.75, 2.1), (2.2, 0.72)], 0.27, tint(SKIN, 0.25))
    limb(c, [(2.0, 3.35), (2.45, 2.75)], 0.36, tint(SHORTS, 0.25))
    limb(c, [(1.85, 3.35), (2.4, 2.05), (1.6, 0.72)], 0.27, SKIN)
    limb(c, [(1.85, 3.35), (2.2, 2.65)], 0.38, SHORTS)
    limb(c, [(1.95, 3.55), (3.35, 4.35)], 0.46, SHIRT)
    limb(c, [(3.4, 4.3), (3.35, 3.2), (2.6, 2.2)], 0.17, SKIN)
    for x in (1.6, 2.2):
        limb(c, [(x, 0.62), (x + 0.42, 0.6)], 0.15, "#111827")
    c.circle((4.15, 4.55), 0.42, color=None, fill=SKIN)
    limb(c, [(4.02, 4.85), (4.28, 4.88)], 0.13, "#3B2A1E")
    for k in range(3):
        x = 4.85 + 0.28 * k
        c.path([(x, 4.3 + 0.08 * k), (x + 0.08, 4.12), (x, 3.95 - 0.08 * k)], color="muted", width=0.9)
    row(c, 7.3, 4.75, 6)
    row(c, 6.7, 1.4, 3)
    row(c, 10.3, 1.4, 3)
    for x, a, b, words in ((8.7, 4.05, 2.1, "muscle"), (10.3, 2.1, 4.05, "liver")):
        c.path([(x, a), (x, b)], color="ink", width=1.1, arrow="->")
        say(c, x + (0.2 if x > 9 else -0.2), 3.07, words, pos="right" if x > 9 else "left")


def limb(c, places, r, colour):
    """A round piece of a body along some places."""
    for p in places:
        c.circle(p, r, color=None, fill=colour)
    for p, q in zip(map(np.array, places), map(np.array, places[1:]), strict=False):
        n = r * np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
        c.polygon([p + n, q + n, q - n, p - n], color=None, fill=colour)


def row(c, x, y, many):
    """A piece with many carbon atoms."""
    at = [(x + 0.88 * k, y + (0.22 if k % 2 else -0.22)) for k in range(many)]
    c.path(at, color="ink", width=1.8)
    for p in at:
        c.circle(p, 0.3, color="ink", width=0.9, fill="#9CA3AF")
