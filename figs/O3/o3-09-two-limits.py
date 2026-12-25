"""O3, Chapter 9, fig:cuh-two-limits. The closed door, the case between and the wide door, each with its question."""

from _o3_09 import A_INK, B_INK, GREY, page, rooms, say, shares, two

from chb.figlib import FULL, figure


@figure("o3-09-two-limits", size=(FULL, 2.95), kind="drawing",
        alt="Three cards. Closed door: two rooms with a wall; ask how many are in each room; the ratio of the products is the ratio of the "
            "shares. Between: two rooms with a narrow door; ask how fast the door is against the exits; the ratio lies between and drifts. "
            "Wide door: two rooms with an open door; ask how high the two passes are; the ratio is share times speed and stays the same.")
def views(c):
    page(c, FULL, 2.95)
    CARDS = (("closed door", 0.0, ("Ask: how many are", "in each room?"), ("Ratio = shares,", "at the end")),
             ("between", 0.55, ("Ask: how fast is the", "door, and the exits?"), ("Ratio in between,", "and it drifts")),
             ("wide door", 1.6, ("Ask: how high are", "the two passes?"), (r"Ratio = share $\times$ speed,", "and it stays")))
    for k, (name, gap, ask, get) in enumerate(CARDS):
        x = 0.1 + 4.48 * k
        c.rounded_rect(x, 0.15, x + 4.25, 7.3, 0.12, color=GREY, width=0.9)
        say(c, x + 2.12, 6.85, r"\textbf{" + name + "}")
        left, right, mid = rooms(c, x + 0.75, 4.15, 2.75, 2.2, gap=gap)
        for i in range(9):
            c.circle((left[0] - 0.42 + 0.42 * (i % 3), left[1] - 0.6 + 0.6 * (i // 3)), 0.09, n=24, fill=A_INK, color=None)
        c.circle((right[0], right[1]), 0.09, n=24, fill=B_INK, color=None)
        c.arrow((x + 0.72, mid), (x + 0.2, mid), color=A_INK, width=1.0)
        c.arrow((x + 3.53, mid), (x + 4.05, mid), color=B_INK, width=1.8)
        for i, t in enumerate(ask):
            say(c, x + 2.12, 3.45 - 0.45 * i, t)
        c.segment((x + 0.4, 2.45), (x + 3.85, 2.45), color=GREY, width=0.6)
        for i, t in enumerate(get):
            say(c, x + 2.12, 1.9 - 0.45 * i, t, color="accent")
        say(c, x + 2.12, 0.65, ("door far slower", "about as fast", "door far faster")[k], color="mutedtext", size="footnotesize")
