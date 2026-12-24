"""O2, Chapter 7, fig:ald-flask-pocket. Three questions, with the answers of the flask and of the pocket of an enzyme."""

from _o2_07 import FULL, GIVE, TAKE, figure, np, page, panel, say, tint

H = 3.1


@figure("o2-07-flask-and-pocket", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with drawings. Three rows ask: who makes the partner rich, who chooses the giver, how many forms come out. The column of the flask answers: a base takes a proton; the choice of the partners; several forms, drawn as four different pairs of shapes. The column of the pocket answers: a lysine makes an enamine; the shape of the pocket; one form, drawn as one pair.")
def both_ways(c):
    page(c, FULL, H)
    left, mid, right = 0.05, 4.35, 8.95
    for x0, x1 in ((mid, 8.8), (right, 13.41)):
        panel(c, x0, 0.05, x1, 7.8)
    m, n = (mid + 8.8) / 2, (right + 13.41) / 2
    flask(c, m, 5.45)
    pocket(c, n, 6.35)
    say(c, m, 5.05, r"\textbf{the flask}")
    say(c, n, 5.05, r"\textbf{the pocket}")
    for y in (4.7, 3.3, 1.9):
        c.segment((left, y), (13.41, y), color="light", width=0.8)
    ask = (("Who makes the", "partner rich?"), ("Who chooses", "the giver?"), ("How many forms", "come out?"))
    here = (("a base", "takes a proton"), ("the choice", "of the partners"), ("several",))
    there = (("a lysine", "makes an enamine"), ("the shape", "of the pocket"), ("one",))
    for k in range(3):
        y = 4.0 - 1.4 * k - (0.05 if k == 2 else 0)
        for j, t in enumerate(ask[k]):
            say(c, left + 0.1, y + 0.21 - 0.42 * j, t, pos="right")
        if k < 2:
            for x, words in ((m, here[k]), (n, there[k])):
                for j, t in enumerate(words):
                    say(c, x, y + 0.21 - 0.42 * j, t)
    say(c, m, 1.55, here[2][0])
    say(c, n, 1.55, there[2][0])
    for x, a, b in ((m - 1.5, 0, 0), (m - 0.5, 1, 1), (m + 0.5, 0, 1), (m + 1.5, 1, 0), (n, 0, 0)):
        form(c, x, 0.75, a, b)


def form(c, x, y, a, b):
    """One form in space of the product: a full or an open wedge up or down on each of the two carbon atoms."""
    p, q = (x - 0.2, y), (x + 0.2, y)
    c.segment(p, q, color="ink", width=1.6)
    for (u, v), up, colour in ((p, a, TAKE), (q, b, GIVE)):
        s = 1 if up == 0 else -1
        c.polygon([(u, v), (u - 0.1, v + 0.42 * s), (u + 0.1, v + 0.42 * s)], color=colour, width=0.9, fill=colour)
        c.circle((u, v), 0.09, color="ink", width=0.6, fill="white")


def flask(c, x, y):
    """A flask with some giver and taker balls."""
    c.polygon([(x - 0.72, y + 0.12), (x + 0.72, y + 0.12), (x + 0.42, y + 0.95), (x - 0.42, y + 0.95)], color=None, fill=tint(TAKE, 0.93))
    c.path([(x - 0.2, y + 2.0), (x - 0.2, y + 1.45), (x - 0.85, y), (x + 0.85, y), (x + 0.2, y + 1.45), (x + 0.2, y + 2.0)], color="ink", width=1.1)
    for u, v, colour in ((-0.45, 0.28, GIVE), (0.4, 0.35, TAKE), (0.0, 0.5, GIVE), (-0.15, 0.8, TAKE), (0.2, 0.78, GIVE), (0.05, 0.2, TAKE)):
        c.circle((x + u, y + v), 0.09, color=None, fill=colour)


def pocket(c, x, y):
    """A cut through an enzyme with a pocket that holds one giver and one taker."""
    t = np.linspace(0, 2 * np.pi, 80)
    r = 0.95 + 0.07 * np.sin(5 * t) + 0.04 * np.cos(3 * t)
    c.polygon([(x + 1.35 * a * np.cos(b), y + 0.95 * a * np.sin(b)) for a, b in zip(r, t, strict=True)], color="ink", width=1.0, fill="#E5E7EB")
    c.polygon([(x - 0.28, y + 1.05), (x - 0.5, y + 0.1), (x - 0.15, y - 0.3), (x + 0.4, y - 0.1), (x + 0.25, y + 1.05)], color="ink", width=1.0, fill="white")
    c.segment((x - 0.31, y + 1.04), (x + 0.28, y + 1.04), color="white", width=3.0)
    c.circle((x - 0.12, y - 0.02), 0.11, color=None, fill=GIVE)
    c.circle((x + 0.02, y + 0.36), 0.11, color=None, fill=TAKE)
