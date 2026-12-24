"""P6, Chapter 4, fig:mon-fails. States for each atom against the temperature, on two scales of powers."""

from _p6_04 import ATM, BOILS, ENERGY, FACTOR, FULL, GREY, MANY, SMALL, WAY, graph, log10, page, states, words

from chb.figlib import figure


@figure("p6-04-where-the-count-fails", size=(FULL, 3.1), kind="graph",
        alt="Four straight lines on scales of powers. Helium begins at 4.2 kelvin with 7.5 states for each atom, far under the "
            "line at one hundred, and crosses that line at 12 kelvin. Hydrogen begins at 20 kelvin with 138, neon at 27 kelvin "
            "with 8900 and argon at 87 kelvin with 460 thousand. All end between a hundred thousand and ten million at 300 "
            "kelvin.")
def f(c):
    page(c, FULL, 3.1)
    marks = (3, 10, 30, 100, 300)
    f = graph(c, (1.7, 1.35, 11.0, 6.7), (log10(3), log10(300)), (0, 7.3), [log10(v) for v in marks], range(8), "temperature / K",
              "states for each atom, $q/N$", xticklabels=[str(v) for v in marks], yticklabels=[rf"10^{{{n}}}" for n in range(8)])
    c.path([tuple(f(log10(3), 0)), tuple(f(log10(300), 0)), tuple(f(log10(300), 2)), tuple(f(log10(3), 2))], closed=True, color=None,
           fill="#FBE9EC", layer=0)
    c.segment(f(log10(3), 2), f(log10(300), 2), color=ENERGY, width=1.2, dash="dashed")
    words(c, 10.8, f(0, 1.65)[1], "less than a hundred: take care", pos="left", color=ENERGY, size=SMALL)
    assert [round(states(g, BOILS[g], ATM), d) for g, d in (("He", 1), ("H2", 0), ("Ne", -2), ("Ar", -4))] == [7.5, 138, 8900, 460000]
    assert abs(log10(states("He", 11.9, ATM)) - 2) < 0.01
    for g, name, color, dash in (("Ar", "Ar", MANY, "solid"), ("Ne", "Ne", FACTOR, "solid"), ("He", "He", WAY, "solid"),
                                 ("H2", r"H$_2$", GREY, "dashed")):
        a = log10(BOILS[g])
        f.curve(lambda x: log10(states(g, 10**x, ATM)), a, log10(300), color=color, width=1.7, dash=dash)
        c.circle(f(a, log10(states(g, BOILS[g], ATM))), 0.09, color=color, width=0.6, fill=color)
        y = f(0, log10(states(g, 300, ATM)))[1]
        words(c, 11.2, y + {"He": 0.05, "H2": -0.12}.get(g, 0), name, pos="right", color=color)
    words(c, 2.0, 6.3, "dot: the boiling point", pos="right", size=SMALL, color=GREY)
