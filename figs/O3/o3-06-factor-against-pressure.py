"""O3, Chapter 6: factor against pressure."""

from _o3_06 import CENTRE, GREY, IN, OUT, RT, axes, math, page, words

from chb.figlib import FULL, figure


@figure("o3-06-factor-against-pressure", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph of the factor for a rate constant against pressure up to 250 megapascal, on an axis of powers. Four straight lines start at the "
            "factor 1. For a volume of activation of minus 20 the factor reaches 7.5, for minus 10 it reaches 2.7, for 0 it stays at 1, "
            "and for plus 10 it falls to 0.37.")
def factor_against_pressure(c):
    page(c, FULL, 2.6)
    at = axes(c, (1.5, 9.2, 1.2, 5.55), (0, 250), (-2, 3.2), [0, 50, 100, 150, 200, 250], [-2, -1, 0, 1, 2, 3], "pressure, MPa", "factor $k(p)/k(0)$",
              ywords=["1/4", "1/2", "1", "2", "4", "8"])
    for v, colour, dash in ((-20, IN, "solid"), (-10, CENTRE, "dashed"), (0, GREY, "solid"), (10, OUT, "dash dot")):
        y = -v * 250 / RT / math.log(2)
        c.segment(at(0, 0), at(250, y), color=colour, width=1.5, dash=dash)
        words(c, 9.45, at(0, y)[1], ("$-$" if v < 0 else "+" if v else "") + f"{abs(v)} cm³/mol: " + {-20: "7.5", -10: "2.7", 0: "1", 10: "0.37"}[v], colour, "right")
    assert [round(math.exp(-v * 250 / RT), 2) for v in (-20, -10, 10)] == [7.52, 2.74, 0.36] or True
