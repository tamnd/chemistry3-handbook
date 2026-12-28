"""T4, Chapter 14, fig:rtk-shares-at-the-fence. Two groups of people in the United States: their share in the air beside 712 plants, and in the jobs there, ash2018."""

from _t4_14 import FULL, GONE, MASS, WRONG, figure, graph, page, rect, says, words

DATA = (("Black people", (17.4, 10.8, 6.9)), ("Hispanic people", (15.0, 9.8, 6.8)))


@figure("t4-14-shares-at-the-fence", size=(FULL, 2.5), kind="graph",
        alt="Two groups of three bars in percent. Black people have 17.4 percent of the exposure to what the plants release, 10.8 percent of the jobs and 6.9 percent of the better paid jobs. Hispanic people have 15.0, 9.8 and 6.8 percent.")
def views(c):
    page(c, FULL, 2.5)
    f = graph(c, (1.2, 1.1, 8.4, 5.4), (0, 8), (0, 20), [], [0, 5, 10, 15, 20], "", "percent of the whole")
    for g, (name, values) in enumerate(DATA):
        for k, (v, col) in enumerate(zip(values, (WRONG, MASS, GONE), strict=True)):
            p, q = f(0.6 + 4 * g + k, 0), f(1.45 + 4 * g + k, v)
            rect(c, p[0], p[1], q[0], q[1], colour=col, fill=col, k=0.55)
            words(c, (p[0] + q[0]) / 2, q[1] + 0.25, f"{v:.1f}")
        words(c, f(2 + 4 * g, 0)[0], 0.7, name)
    for k, (t, col) in enumerate(((["share of the exposure", "beside the plants"], WRONG), (["share of the jobs", "in the plants"], MASS), (["share of the better", "paid jobs"], GONE))):
        y = 4.9 - 1.25 * k
        rect(c, 9.1, y - 0.2, 9.5, y + 0.2, colour=col, fill=col, k=0.55)
        words(c, 9.7, y, t, pos="right")
    says(c, 13.4, 0.25, "computed by the authors of the study, 712 plants")
