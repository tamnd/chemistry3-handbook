"""T3, Chapter 10, fig:lca-look-here. The four words of the chapter on one page."""

from _t3 import GREY, LINE, dotted_box, link, box, page, words

from chb.figlib import figure


@figure("t3-10-look-here-first", size=(5.3, 2.8), kind="drawing",
        alt="Four boxes in a row with arrows between them. Service: what is done for whom. Line: what is inside. Table: what crosses the line, in kilograms and kilowatt hours. Factor: kilograms of carbon dioxide for one unit. Behind the last one stands the result.")
def fig(c):
    page(c, 5.3, 2.8)
    rows = (("service", "100 days", "with a shirt"), ("line", "what is in,", "what is out"), ("table", "0.15 kg,", "4.7 kWh"), ("factor", "22.3 for a kg,", "0.18 for a kWh"))
    b = [box(c, 1.65 + 3.39 * k, 4.6, 2.85, 1.9, [r[1], r[2]], strong=k == 0) for k, r in enumerate(rows)]
    for k, r in enumerate(rows):
        words(c, 1.65 + 3.39 * k, 5.95, f"{k + 1}. {r[0]}")
    for p, q in zip(b, b[1:]):
        link(c, p, q)
    box(c, 11.82, 1.7, 2.85, 1.3, ["4.3 kg", "of CO$_2$e"], strong=True)
    c.arrow((11.82, 3.6), (11.82, 2.4), width=0.9)
    dotted_box(c, 3.45, 3.45, 6.63, 5.75)
    words(c, 5.0, 1.7, ["Change one of the four,", "and the result is another one."])
