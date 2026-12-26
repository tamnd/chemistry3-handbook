"""F6, Chapter 6, fig:atw-sums. The six simple weights as circles, and five compounds as sums of them."""

from _f6_06 import FULL, GREY, INK, SIMPLE, SOURCE, TABLE, W, ball, box, figure, group, page, say, tidy, tint, total


FIVE = ("HO", "NH", "CH", "OCO", "OSO")
NAMES = {"HO": "water", "NH": "ammonia", "CH": "olefiant gas", "OCO": "carbonic acid", "OSO": "sulphuric acid"}
PRINTED = {name: weight for name, weight, _ in TABLE}
assert all(round(total(a), 1) == PRINTED[NAMES[a]] for a in FIVE)


@figure("f6-06-sums-that-fit", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="On top six circles with letters and weights: H 1, N 4.2, C 4.3, O 5.5, P 7.2, S 14.4. Under them five compounds as "
            "touching circles with their sums: water 1 + 5.5 = 6.5, ammonia 4.2 + 1 = 5.2, olefiant gas 4.3 + 1 = 5.3, carbonic "
            "acid 5.5 + 4.3 + 5.5 = 15.3, sulphuric acid 5.5 + 14.4 + 5.5 = 25.4.")
def sums_that_fit(c):
    page(c, FULL, 2.95)
    box(c, 0.05, 5.0, W - 0.05, 7.4, tint(SOURCE, 0.93))
    for k, (name, weight) in enumerate(SIMPLE.items()):
        x = 1.75 + 2.0 * k
        ball(c, x, 6.55, name, 0.42, size="normalsize")
        say(c, x, 5.7, rf"\textbf{{{tidy(weight)}}}", color=SOURCE, size="normalsize")
    say(c, W / 2, 5.25, "six weights from analyses", color=GREY)
    for k, atoms in enumerate(FIVE):
        x = 1.35 + 2.69 * k
        group(c, x, 3.7, list(atoms), 0.4 if len(atoms) == 2 else 0.36)
        say(c, x, 2.7, " + ".join(tidy(SIMPLE[a]) for a in atoms))
        say(c, x, 2.15, rf"= \textbf{{{tidy(total(atoms))}}}", size="normalsize")
        say(c, x, 1.5, NAMES[atoms], color=INK)
    c.segment((0.05, 1.05), (W - 0.05, 1.05), color=GREY, width=0.6)
    say(c, W / 2, 0.6, "five sums: each of them is a number of the printed table", color=GREY)
