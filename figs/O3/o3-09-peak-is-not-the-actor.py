"""O3, Chapter 9, fig:cuh-peak-is-not-the-actor. Shares, speeds and parts of the product for three shapes."""

from _o3_09 import A_INK, B_INK, C_INK, model, page, say, tint

from chb.figlib import FULL, figure

SHARE, SPEED = (91, 9, 0.2), (1, 1, 10_000)
MADE = [a * b for a, b in zip(SHARE, SPEED, strict=True)]
PART = [100 * m / sum(MADE) for m in MADE]
assert [round(p) for p in PART] == [4, 0, 95] and PART[1] < 0.5


@figure("o3-09-peak-is-not-the-actor", size=(FULL, 2.4), kind="graph",
        alt="Three columns of bars for the shapes A, B and C. Share: 91, 9 and 0.2. Speed of the exit: 1, 1 and 10,000. Part of the "
            "product: 4, less than 1 and 95 percent.")
def views(c):
    page(c, FULL, 2.4)
    for x, t in ((1.0, "share: the peak"), (6.1, "speed"), (8.5, "part of the product")):
        say(c, x, 5.55, t, pos="right", color="mutedtext")
    for k, (name, ink) in enumerate((("A", A_INK), ("B", B_INK), ("C", C_INK))):
        y = 4.6 - 1.25 * k
        say(c, 0.4, y, r"\textbf{" + name + "}", color=ink)
        for x0, w, v, t in ((1.0, 3.6, SHARE[k], f"{SHARE[k]}"), (8.5, 3.6, PART[k], ("4 \\%", "less than 1 \\%", "95 \\%")[k])):
            u = max(w * v / 100, 0.02)
            c.path([(x0, y - 0.3), (x0 + u, y - 0.3), (x0 + u, y + 0.3), (x0, y + 0.3)], closed=True, color=ink, width=0.8, fill=tint(ink, 0.45))
            say(c, x0 + u + 0.15, y, t, pos="right", color=ink)
        say(c, 5.6, y, r"$\times$")
        say(c, 6.1, y, ("1", "1", "10,000")[k], pos="right")
        say(c, 7.9, y, r"$\rightarrow$")
    say(c, 1.0, 0.95, "seen: A and B", pos="right")
    say(c, 8.5, 0.95, "at work: C", pos="right")
    model(c, 13.3, 0.3)
