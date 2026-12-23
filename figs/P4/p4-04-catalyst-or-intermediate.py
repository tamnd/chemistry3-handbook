"""P4, Chapter 4, fig:ste-catalyst-or-intermediate. The same two steps twice: follow NO, then follow NO2."""

from _p4_04 import FULL, HIDDEN, USED, page, term, tint

from chb.figlib import figure


def pair(c, x, who, color):
    """The two steps in frames; the terms of `who` are marked. Gives their places."""
    out = []
    for y, words in ((3.35, ("NO", "+", "O3", "->", "NO2", "+", "O2")), (1.75, ("NO2", "+", "O", "->", "NO", "+", "O2"))):
        c.rounded_rect(x, y, x + 6.3, y + 0.85, 0.12, color="#0F6868", width=0.9, fill=tint("#0F6868", 0.96))
        for i, w in enumerate(words):
            u = x + 0.55 + (0, 0.62, 1.2, 2.15, 3.2, 3.95, 4.65)[i]
            if w == "->":
                c.arrow((u - 0.35, y + 0.42), (u + 0.35, y + 0.42), width=1.0)
                continue
            if w == who:
                c.circle((u, y + 0.42), 0.4, n=48, color=color, width=1.1, fill=tint(color, 0.85))
                out.append((u, y + 0.42))
            c.label((u, y + 0.42), w if w == "+" else term(w), pos="center", color=color if w == who else "ink")
    return out


def bent(c, p, q, color):
    (x0, y0), (x1, y1) = p, q
    y0, y1 = y0 - 0.42, y1 + 0.42
    pts = [(x0 + (x1 - x0) * (3 * s * s - 2 * s ** 3), y0 + (y1 - y0) * s) for s in [i / 20 for i in range(21)]]
    c.path(pts, color=color, width=1.4, arrow="->")


@figure("p4-04-catalyst-or-intermediate", size=(FULL, 1.95), kind="mechanism",
        alt="The steps NO and O3 give NO2 and O2, and NO2 and O give NO and O2, stand twice. Left an arrow goes from NO in step 1 to NO in step 2: used first, "
            "made again, a catalyst. Right an arrow goes from NO2 in step 1 to NO2 in step 2: made first, used later, an intermediate.")
def read_twice(c):
    page(c, FULL, 1.95)
    (p, q) = pair(c, 0.1, "NO", USED)
    bent(c, p, q, USED)
    (p, q) = pair(c, 7.05, "NO2", HIDDEN)
    bent(c, p, q, HIDDEN)
    for x, head, words, color in ((3.25, "catalyst", "used first, made again", USED), (10.2, "intermediate", "made first, used later", HIDDEN)):
        c.text((x, 1.2), head, pos="center", color=color)
        c.text((x, 0.7), words, pos="center", color="muted")
    c.text((3.25, 4.6), r"follow $\mathrm{NO}$", pos="center", color=USED)
    c.text((10.2, 4.6), r"follow $\mathrm{NO_2}$", pos="center", color=HIDDEN)
