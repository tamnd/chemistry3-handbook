"""O2, Chapter 7, fig:ald-fat-grows. A chain grows by two carbon atoms in each round. The still twin of interactive/fat-round-counter."""

from _o2_07 import FULL, GIVE, figure, page, say

H = 2.95
OLD = "#6B7280"


@figure("o2-07-fat-grows-by-two", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Eight rows of balls. The start has two balls. After each round the chain has two balls more, and the two new ones are orange: 2, 4, 6, 8, 10, 12, 14 and 16 carbon atoms after 0 to 7 rounds. At the right stands the number of carbon dioxide molecules that left, 0 to 7.")
def grows(c):
    page(c, FULL, H)
    say(c, 0.75, 7.1, "round", "mutedtext")
    say(c, 10.85, 7.1, "atoms of C", "mutedtext")
    c.text((12.65, 7.1), r"$\mathrm{CO_2}$ lost", color="mutedtext")
    for n in range(8):
        y = 6.35 - 0.83 * n
        say(c, 0.75, y, str(n))
        many = 2 + 2 * n
        at = [(1.75 + 0.52 * k, y + (0.1 if k % 2 else -0.1)) for k in range(many)]
        c.path(at, color="ink", width=1.4)
        for k, p in enumerate(at):
            new = n > 0 and k < 2
            c.circle(p, 0.19, color=GIVE if new else "ink", width=0.8, fill=GIVE if new else OLD)
        say(c, 10.85, y, r"\textbf{" + str(many) + "}")
        say(c, 12.65, y, str(n))
