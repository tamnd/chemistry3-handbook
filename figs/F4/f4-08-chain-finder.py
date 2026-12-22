"""F4, Chapter 8, fig:chn-chain-finder. The four ends of 4-ethyl-3-methylheptane, and the six ways between them. The moving figure is
interactive/chain-finder."""

from itertools import combinations

from _f4_chain import CHAIN, MINUS, bent, name_of, page, path, skeleton

from chb.figlib import FULL, figure, molecules

MOL = bent(molecules.structure("structures/4-ethyl-3-methylheptane.yaml"), 210, 90, 150, 30, 90, 30, -30, 30, -30)
ENDS = {"A": 1, "B": 4, "C": 7, "D": 10}
WAYS = {a + b: len(path(MOL, ENDS[a], ENDS[b])) for a, b in combinations("ABCD", 2)}
assert name_of(MOL) == "4-ethyl-3-methylheptane"
assert WAYS == {"AB": 4, "AC": 6, "AD": 7, "BC": 5, "BD": 6, "CD": 6}


@figure("f4-08-chain-finder", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="On the left a skeleton with ten carbons and four ends, A to D. The chain from A to D is on a coloured band. On the right a "
            "table of bars with the carbons on each way: A to B 4, A to C 6, A to D 7, B to C 5, B to D 6, C to D 6.")
def chain_finder(c):
    page(c, FULL, 1.9)
    d = skeleton(c, MOL, (3.4, 2.4), bond=0.95, highlight=path(MOL, 1, 10))
    for name, n in ENDS.items():
        p, q = d.atom(n), d.atom(MOL.neighbours(n)[0])
        c.text((p[0] + 0.33 * (p[0] - q[0]), p[1] + 0.33 * (p[1] - q[1])), rf"\textbf{{{name}}}", color=MINUS)
    for k, (way, n) in enumerate(WAYS.items()):
        y = 4.2 - 0.7 * k
        best = n == max(WAYS.values())
        c.text((7.9, y), rf"\strut {way[0]} to {way[1]}", pos="left", gap=0)
        for i in range(n):
            c.circle((8.35 + 0.42 * i, y), 0.14, n=24, fill=CHAIN if best else "#94A3B8", color="white", width=0.5)
        c.text((8.35 + 0.42 * n + 0.1, y), rf"\strut \textbf{{{n}}}" if best else rf"\strut {n}", pos="right", gap=0,
               color=CHAIN if best else "mutedtext")
