"""P6, Chapter 4, fig:mon-problem-neon. The entropy of three kinds of neon atoms."""

from _p6_04 import FACTOR, FULL, GREY, MARK, SMALL, entropy_of_translation, graph, page, words

from chb.figlib import figure


@figure("p6-04-problem-neon-and-its-brothers", size=(FULL, 2.4), kind="graph",
        alt="Three open points against the mass, on a rising line. At 19.992 u the entropy is 146.21, at 20.994 u it is 146.82 and "
            "at 21.991 u it is 147.40 joules per kelvin and mole. The scale of the entropy goes from 145 to 148.")
def f(c):
    page(c, FULL, 2.4)
    f = graph(c, (1.7, 1.35, 11.6, 4.9), (19.5, 22.5), (145, 148), (20, 21, 22), (145, 146, 147, 148), "mass of an atom / u",
              "entropy of a mole / (J/(K mol))")
    f.curve(entropy_of_translation, 19.5, 22.5, color=GREY, width=0.9, dash="dashed")
    for m, s in ((19.992, "146.21"), (20.994, "146.82"), (21.991, "147.40")):
        v = entropy_of_translation(m)
        assert f"{v:.2f}" == s, v
        c.circle(f(m, v), 0.09, color=FACTOR, width=1.2, fill="white", layer=MARK)
        words(c, *(f(m, v) + (0.15, -0.32)), s, pos="right", size=SMALL, color=FACTOR)
