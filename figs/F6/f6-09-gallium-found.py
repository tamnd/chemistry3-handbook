"""F6, Chapter 9, fig:crd-gallium-found. The density of the metal under aluminium: the forecast of 1871, the first piece and the clean metal."""

from _f6_09 import FULL, GREY, SLIP, SOURCE, dot, figure, page, say, tint

X0, X1 = 1.5, 13.2
Y = lambda v: 1.35 + 1.55 * (v - 4.3)


@figure("f6-09-gallium-found", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A scale of density from 4.5 to 6.5. A pale band goes from 5.3 to 6.5, and a black line at 5.9 is the number that Mendeleev printed. The first piece of gallium has 4.7, an orange dot below the band. The metal without sodium has 5.9, a blue dot on the line.")
def found(c):
    page(c, FULL, 2.35)
    c.polygon([(X0, Y(5.3)), (X1, Y(5.3)), (X1, Y(6.5)), (X0, Y(6.5))], color=None, fill=tint(SOURCE, 0.88))
    c.segment((X0, 1.2), (X0, 5.3), color=GREY, width=1.1)
    c.segment((X0, 1.2), (X1, 1.2), color=GREY, width=1.1)
    for k in range(5):
        v = 4.5 + 0.5 * k
        c.segment((X0 - 0.08, Y(v)), (X0, Y(v)), color=GREY, width=1.0)
        say(c, X0 - 0.15, Y(v), f"{v:.1f}", pos="left", color=GREY)
    say(c, X0 + 0.15, 5.55, r"density in g/cm$^3$", pos="right", color=GREY)
    c.segment((X0, Y(5.9)), (X1, Y(5.9)), color="ink", width=1.6)
    say(c, X0 + 0.2, Y(5.9) + 0.25, "nearly 5.9, printed in the forecast", pos="right")
    say(c, X0 + 0.2, Y(5.3) + 0.25, "your band, 5.3 to 6.5", pos="right", color=SOURCE)
    dot(c, 7.6, Y(4.7), "slip", r=0.12)
    say(c, 7.85, Y(4.7), "4.7", pos="right", color=SLIP)
    dot(c, 11.3, Y(5.9), "source", r=0.12)
    say(c, 11.5, Y(5.9) + 0.27, "5.9", pos="right", color=SOURCE)
    c.arrow((7.85, Y(4.7) + 0.25), (11.05, Y(5.9) - 0.12), color=GREY, width=1.2)
    for x, words in ((3.6, ["1871", "four neighbours"]), (7.6, ["the first piece,", "with sodium in it"]), (11.3, ["the same metal,", "without sodium"])):
        say(c, x, 0.8, words)
