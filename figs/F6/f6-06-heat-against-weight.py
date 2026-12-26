"""F6, Chapter 6, fig:atw-heat-weight. Copper on the three steps that the analysis allows. The still picture of the moving figure atw-heat-against-weight."""

from _f6_06 import B1814, FULL, GREY, HEAT, INK, SLIP, SOURCE, TODAY, dot, figure, page, say, tint


FULLWEIGHT = 0.16 * B1814["copper"]
H = HEAT["copper"][0]
STEPS = (("1/4", FULLWEIGHT / 4), ("1/2", FULLWEIGHT / 2), ("1", FULLWEIGHT))
assert [round(H * a, 1) for _, a in STEPS] == [3.1, 6.1, 12.2]


@figure("f6-06-heat-against-weight", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph. Across: the weight of the atom with oxygen as 16, from 0 to 140. Up: the specific heat with water as 1, from "
            "0 to 0.2. A falling curve shows where the product is 6.0. At the height 0.0949 of copper stand three points: 32.3, a "
            "quarter of the weight of 1814, product 3.1; 64.5, one half, product 6.1, on the curve; 129, the whole weight, "
            "product 12.2.")
def heat_against_weight(c):
    page(c, FULL, 2.9)
    X = lambda a: 1.4 + 0.081 * a
    Y = lambda h: 1.25 + 26.5 * h
    for h in range(0, 21, 5):
        c.segment((X(0), Y(h / 100)), (X(140), Y(h / 100)), color=tint(GREY, 0.75), width=0.6)
        say(c, X(0) - 0.15, Y(h / 100), f"{h / 100:.2f}" if h else "0", pos="left", color=GREY)
    for a in range(0, 141, 20):
        c.segment((X(a), Y(0) - 0.08), (X(a), Y(0)), color=GREY, width=0.9)
        say(c, X(a), Y(0) - 0.38, str(a), color=GREY)
    c.path([(X(0), Y(0.208)), (X(0), Y(0)), (X(140) + 0.2, Y(0))], color=GREY, width=1.2)
    c.path([(X(a), Y(6 / a)) for a in range(30, 141)], color=TODAY, width=2.0)
    c.segment((X(0), Y(H)), (X(140), Y(H)), color=SOURCE, width=1.0, dash="dashed")
    for words, a in STEPS:
        fits = words == "1/2"
        dot(c, X(a), Y(H), "source" if fits else "slip", r=0.13)
        c.segment((X(a), Y(0)), (X(a), Y(H) - 0.15), color=GREY, width=0.7, dash="dotted")
        ink = SOURCE if fits else SLIP
        say(c, X(a) + (0.15 if words != "1" else 0), Y(H) + (0.95 if fits else 0.85 if words == "1" else -0.42), [rf"\textbf{{{words}}} of 129", rf"product {H * a:.1f}"],
            pos="right" if words != "1" else "center", color=ink)
    say(c, X(75), Y(0.165), ["on the curve the product is 6.0"], pos="right", color=TODAY)
    say(c, X(88), Y(H) - 0.35, "copper, heat 0.0949", pos="right", color=SOURCE)
    say(c, X(70), 0.35, "weight of the atom, oxygen = 16", color=GREY)
    say(c, X(0) + 0.15, Y(0.2) + 0.35, "specific heat, water = 1", pos="right", color=GREY)
    assert INK
