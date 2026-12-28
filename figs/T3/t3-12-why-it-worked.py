"""T3, Chapter 12, fig:gwr-why-it-worked. Five reasons as five legs of a table."""

from _t3 import GREY, MASS, page, tint, words

from chb.figlib import FULL, figure


@figure("t3-12-why-it-worked", size=(FULL, 2.8), kind="drawing",
        alt="A long table top with the words the use falls. It stands on five legs named few makers, a substitute, a fund, dates, "
            "an account. Under each leg stands what it does: they can sit together, nobody loses the job, the poor are paid, firms "
            "can plan, all can look.")
def views(c):
    page(c, FULL, 2.8)
    c.polygon([(0.4, 5.1), (13.06, 5.1), (13.06, 5.75), (0.4, 5.75)], fill=tint(MASS, 0.7), color=MASS, width=1.4)
    words(c, 6.73, 5.425, "the use of the gases falls", colour="ink")
    for k, (name, why) in enumerate((("few makers", ["they fit round", "one table"]), ("a substitute", ["the cold box", "stays cold"]), ("a fund", ["the change", "is paid for"]), ("dates", ["a firm can", "plan"]), ("an account", ["the others", "can look"]))):
        x = 1.65 + 2.54 * k
        c.polygon([(x - 0.16, 3.15), (x + 0.16, 3.15), (x + 0.22, 5.1), (x - 0.22, 5.1)], fill=tint(MASS, 0.5), color=MASS, width=1.1)
        words(c, x, 2.65, name)
        words(c, x, 1.65, why, colour="mutedtext")
    c.segment((0.3, 3.15), (13.16, 3.15), color=GREY, width=1)
    words(c, 6.73, 0.6, "Take one leg away in your mind. Does the table still stand?", colour="mutedtext")
