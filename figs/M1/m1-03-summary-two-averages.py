"""M1, Chapter 3, fig:avg-summary. The two averages side by side."""

from _m1_03 import FULL, GREY, MASS, NUM, bold, figure, frame, mark, page, say, straight, tint

SIDES = [("n", NUM, "number average", "each chain has one vote", r"$M_\mathrm{n} = \frac{\sum N_i M_i}{\sum N_i}$", "20 kg/mol",
          ["osmotic pressure", "counting of the ends", "the column"], ["a few short chains"]),
         ("w", MASS, "mass average", "each gram has one vote", r"$M_\mathrm{w} = \frac{\sum N_i M_i^2}{\sum N_i M_i}$", "30 kg/mol",
          ["scattered light", "the column"], ["a few long chains"])]
CHAINS = (2, 2, 8)                                      # beads of 5 kg/mol
assert 5 * sum(CHAINS) / 3 == 20 and 5 * sum(n * n for n in CHAINS) / sum(CHAINS) == 30


@figure("m1-03-summary-two-averages", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Two panels. Left the number average: each chain has one vote, the formula, the example of three chains with 20 kilograms per mole, measured by osmotic pressure, by counting ends and by the column, upset by tiny molecules. Right the mass average: each gram has "
            "one vote, 30 kilograms per mole, measured by scattered light and by the column, upset by giant molecules.")
def summary(c):
    page(c, FULL, 2.95)
    for k, (kind, ink, name, vote, rule, value, who, upset) in enumerate(SIDES):
        x = 0.1 + 6.75 * k
        frame(c, x, 0.15, x + 6.5, 7.3, ink, tint(ink, 0.96), 1.2)
        mark(c, x + 0.4, 6.85, kind, 0.12)
        say(c, x + 0.75, 6.85, bold(name), pos="right", color=ink)
        say(c, x + 0.4, 6.25, vote, pos="right")
        c.text((x + 1.95, 5.15), rule, gap=0, color=ink, size="normalsize")
        for j, n in enumerate(CHAINS):
            straight(c, x + 0.45, 3.9 - 0.42 * j, n, 0.33, 0.13, ink if kind == "w" or True else GREY)
        say(c, x + 4.3, 3.48, bold(value), pos="right", color=ink)
        say(c, x + 0.4, 2.25, "measured by", pos="right", color=GREY)
        say(c, x + 0.4, 1.8, who, pos="right")
        say(c, x + 3.6, 2.25, "upset by", pos="right", color=GREY)
        say(c, x + 3.6, 1.8, upset, pos="right")
