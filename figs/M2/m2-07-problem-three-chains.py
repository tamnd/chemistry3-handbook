"""M2, Chapter 7, fig:rtb-problem-chains. Three chains with their links in electronvolts, for a problem."""

from _m2_bands import COPPER, FULL, figure, page, say, tint

CHAINS = [("a", 1.0, 1.0), ("b", 1.3, 0.7), ("c", 0.9, 1.1)]
assert all(abs(p + q - 2) < 1e-9 for _, p, q in CHAINS)


@figure("m2-07-problem-three-chains", size=(FULL, 2.4), kind="drawing",
        alt="Three chains of eight atoms with the size of the links in electronvolts. Chain a: all links 1.0. Chain b: 1.3 and 0.7 in turn. Chain c: 0.9 and 1.1 in turn.")
def chains(c):
    page(c, FULL, 2.4)
    for k, (name, p, q) in enumerate(CHAINS):
        y = 5.0 - 1.9 * k
        say(c, 1.0, y, name)
        for i in range(8):
            x = 2.2 + 1.3 * i
            if i < 7:
                v = p if i % 2 == 0 else q
                c.segment((x, y), (x + 1.3, y), color="ink", width=1 + 5 * (v - 0.7))
                c.text((x + 0.65, y + 0.12), f"{v:.1f}", pos="above", gap=2)
            c.circle((x, y), 0.25, color=COPPER, width=0.8, fill=tint(COPPER, 0.55))
