"""O3, Chapter 8, fig:kie-check-largest. The law for three pairs of wavenumbers, with letters and without names."""

from _o3_08 import curve, figure, graph, largest, letter, page
W, H = 4.24, 2.7
SETS = [("A", 3400, 2480, "solid"), ("B", 2900, 2100, "dashed"), ("C", 1200, 890, "dash dot")]


@figure("o3-08-check-largest-effect", size=(W, H), aspect="auto", kind="graph",
        alt="Three falling curves of the largest usual effect against the temperature from 0 to 200 degrees Celsius. A falls from 11.3 to 4.1, B "
            "from 8.2 to 3.4, and C from 2.3 to 1.6.")
def check_largest(c):
    page(c, W, H)
    f = graph(c, (0.95, 1.1, 9.6, 6.0), (0, 200), (0, 12), "temperature in °C", "$k_\\mathrm{H}/k_\\mathrm{D}$", [0, 50, 100, 150, 200],
              [0, 2, 4, 6, 8, 10, 12])
    for t, a, b, dash in SETS:
        curve(c, f, lambda v, a=a, b=b: largest(a, b, v), 0, 200, "ink", 1.3, dash)
        letter(c, 10.15, f(200, largest(a, b, 200))[1] + (0.12 if t == "A" else -0.12 if t == "B" else 0), t)
