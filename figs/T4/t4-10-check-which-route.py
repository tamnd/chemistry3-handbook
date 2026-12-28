"""T4, Chapter 10, fig:ole-check-which-route. Two invented routes to one product: what the equation asks for, and the yield."""

from _t4_10 import GONE, GOOD, GREY, MASS, W92, figure, says, tint, words

H = 2.3
ROUTES = [("route X", 1.25, 60), ("route Y", 1.625, 95)]
assert [round(100 * m / y, 2) for _, m, y in ROUTES] == [2.08, 1.71]


@figure("t4-10-check-which-route", size=(W92, H), aspect="auto", kind="graph",
        alt="Two bars. By its equation route X takes 1.25 tonnes of raw material for 1 tonne of product and 0.25 tonnes of rest, with a yield of 60 percent. Route "
            "Y takes 1.625 tonnes for 1 tonne of product and 0.625 tonnes of rest, with a yield of 95 percent.")
def views(c):
    c.view(0, 2.54 * W92, 0, 2.54 * H)
    words(c, 0.2, 5.45, "raw material for 1 t of product, by the equation", pos="right")
    words(c, 10.9, 5.45, "yield")
    for k, (name, m, y) in enumerate(ROUTES):
        yy, w = 4.1 - 1.75 * k, 4.6
        words(c, 0.2, yy, name, pos="right")
        c.polygon([(1.9, yy - 0.42), (1.9 + w, yy - 0.42), (1.9 + w, yy + 0.42), (1.9, yy + 0.42)], fill=tint(GOOD, 0.7), color="ink", width=1.0)
        c.polygon([(1.9 + w, yy - 0.42), (1.9 + w * m, yy - 0.42), (1.9 + w * m, yy + 0.42), (1.9 + w, yy + 0.42)], fill=tint(GONE, 0.7), color="ink", width=1.0)
        words(c, 1.9 + w / 2, yy, "product 1 t", colour=GOOD)
        words(c, 1.9 + w * (1 + m) / 2, yy, "rest" if m < 1.4 else "rest 0.625 t", colour=GONE)
        words(c, 1.9 + w * m, yy + 0.72, f"{m} t", colour=MASS)
        c.rounded_rect(10.1, yy - 0.42, 11.7, yy + 0.42, 0.12, fill=tint(GREY, 0.9), color=GREY, width=1.0)
        words(c, 10.9, yy, rf"{y} \%")
    says(c, 11.9, 0.55, "invented")
