"""E3, Chapter 7, fig:oil-lab. The tocopherols of the two oils in 45 days, read from a figure of the paper."""

from _e3_07 import COMPUTED, FULL, LATE, dot, figure, graph, oil, page, table, words


@figure("e3-07-lab-oven-test-data", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Two graphs with filled points. Left, the crude oil: alpha-tocopherol falls from 444 to 13 and gamma-tocopherol from "
            "571 to 51 mg per kilogram. Right, the refined oil on a scale that is 20 times finer: alpha stays between 18 and 21, "
            "gamma falls from 5 to 3.")
def oven(c):
    page(c, FULL, 2.85)
    rows = table("tocopherol")
    days = [r["day"] for r in rows]
    for name, box, top, ticks in (("crude", (1.3, 1.35, 6.3, 5.7), 600, [0, 100, 200, 300, 400, 500, 600]), ("refined", (8.0, 1.35, 13.0, 5.7), 30, [0, 5, 10, 15, 20, 25, 30])):
        f = graph(c, (0, 48), (0, top), box, [0, 10, 20, 30, 40], ticks, "time in days at 60 °C", f"{name} oil, mg/kg")
        for kind, color in (("alpha", COMPUTED), ("gamma", LATE)):
            ys = [r[f"{kind}_{name}"] for r in rows]
            f.trace(days, ys, color, 1.2)
            for d, y in zip(days, ys, strict=True):
                dot(c, f.P((d, y)), "full", color)
        for kind, color, at in (("α", COMPUTED, (4, 170) if name == "crude" else (15, 22.6)), ("γ", LATE, (20, 420) if name == "crude" else (15, 7.2))):
            words(c, *f.P(at), kind, color=color)
