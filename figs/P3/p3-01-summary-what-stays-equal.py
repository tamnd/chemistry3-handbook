"""P3, Chapter 1, fig:zer-summary. The ideas of the chapter and how one leads to the next."""

from _p3 import GIBBS, HEAT, STOCK, STRUT, WORK, page
from _p3_ideas import box, link

from chb.figlib import FULL, figure

W, H = FULL, 3.1


@figure("p3-01-summary-what-stays-equal", size=(W, H), kind="map",
        alt="A map of ideas. The hand feels a flow; when no heat flows the temperature is equal; a third body may compare: the zeroth law; a thin gas gives the number in kelvin. From there down: "
            "a border and two numbers give a state. A state has T, U and V, whatever the path was. Heat and work cross the border and depend on the path.")
def summary(c):
    page(c, W, H)
    a = box(c, 1.75, 6.75, 3.1, 1.15, ["the hand", "feels a flow"], HEAT)
    b = box(c, 6.73, 6.75, 3.3, 1.15, ["no flow:", "equal temperature"], STOCK, strong=True)
    d = box(c, 11.6, 6.75, 3.3, 1.15, ["a third body", "speaks for two"], STOCK)
    e = box(c, 11.6, 4.05, 3.3, 1.15, ["thin gas:", "a number in K"], GIBBS, strong=True)
    f = box(c, 6.73, 4.05, 3.3, 1.15, ["a state: a point", "on the map"], STOCK, strong=True)
    g = box(c, 1.75, 4.05, 3.1, 1.15, ["a border", "around the system"], STOCK)
    h = box(c, 3.6, 1.0, 4.6, 1.15, ["heat, work: crossed,", "depend on the path"], WORK)
    i = box(c, 9.8, 1.0, 5.2, 1.15, ["$T$, $V$, $U$: the state has them,", "the path is forgotten"], GIBBS)
    link(c, a, b, STRUT + "wait", side=1)
    link(c, b, d, STRUT + "law 0", side=1)
    link(c, d, e, STRUT + "which one?", side=-1)
    link(c, e, f, STRUT + "and $V$", side=-1)
    link(c, g, f, STRUT + "inside", side=1)
    link(c, g, h, STRUT + "across", side=-1)
    link(c, f, i, STRUT + "has", side=1)
