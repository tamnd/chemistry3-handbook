"""M1, Chapter 3, fig:avg-ask. The same three chains, asked twice: once each chain speaks, once each bead."""

from _m1_03 import FULL, GREY, MASS, NUM, SOFT, bold, figure, frame, mark, page, say, tint

CHAINS = [2, 2, 8]
BY_CHAIN = [5 * n for n in CHAINS]
BY_BEAD = [5 * n for n in CHAINS for _ in range(n)]
assert sum(BY_CHAIN) / len(BY_CHAIN) == 20 and sum(BY_BEAD) / len(BY_BEAD) == 30


def balloon(c, x, y, words, ink):
    frame(c, x - 0.29, y - 0.2, x + 0.29, y + 0.2, ink, "white", 0.8, r=0.07)
    c.segment((x, y - 0.2), (x, y - 0.38), color=ink, width=0.8)
    say(c, x, y, words, color=ink)


@figure("m1-03-ask-the-chains-ask-the-grams", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two panels with the same three chains. On the left each chain has one speech balloon: 10, 10 and 40, so the mean is 60 divided by 3, which is 20. On the right each bead has a balloon: four say 10 and eight say 40, so the mean is 360 "
            "divided by 12, which is 30.")
def ask(c):
    page(c, FULL, 2.6)
    for x0, ink, kind, words, total in ((0.1, NUM, "n", "each chain speaks", r"$\frac{10+10+40}{3}=20$"),
                                        (6.85, MASS, "w", "each bead speaks", r"$\frac{4\times 10+8\times 40}{12}=30$")):
        frame(c, x0, 0.15, x0 + 6.5, 6.45, SOFT)
        mark(c, x0 + 0.35, 6.02, kind)
        say(c, x0 + 0.6, 6.02, bold(words), pos="right", color=ink)
        y = 4.55
        for n in CHAINS:
            a = x0 + 0.55
            c.segment((a, y), (a + 0.76 * (n - 1), y), color=GREY, width=1.2)
            for k in range(n):
                c.circle((a + 0.76 * k, y), 0.2, n=20, color=ink if kind == "w" else GREY, fill=tint(ink if kind == "w" else GREY, 0.6), width=0.9)
                if kind == "w":
                    balloon(c, a + 0.76 * k, y + 0.62, str(5 * n), ink)
            if kind == "n":
                balloon(c, a + 0.38 * (n - 1), y + 0.62, str(5 * n), ink)
            y -= 1.35
        c.text((x0 + 3.25, 0.75), total, pos="center", gap=0, color=ink)
