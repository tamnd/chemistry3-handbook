"""O3, Chapter 7, fig:ham-line. The nine esters with hydroxide, the best line and the band of 95 % for the line."""

from _o3_07 import FULL, HEIGHT_NINE, NINE, RATE_NAME, RHO_NINE, band, dot, esters, figure, graph, line, name, page, say


@figure("o3-07-hammett-line-of-the-esters", size=(FULL, 3.35), aspect="auto", kind="graph",
        alt="A graph of the logarithm of the relative rate against sigma for nine ethyl benzoates with hydroxide. The points rise from para "
            "OCH3 at minus 0.27 and minus 0.67 to para NO2 at 0.77 and 2.02. A straight line with the slope 2.48 goes through them, with a "
            "narrow grey band around it.")
def hammett_line(c):
    page(c, FULL, 3.35)
    f = graph(c, (1.3, 1.15, 13.0, 7.7), (-0.4, 0.9), (-1, 2.5), r"$\sigma$ from the acids in water", RATE_NAME,
              [-0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8], [-1, 0, 1, 2], yd=0)
    band(c, f, NINE, -0.36, 0.86, 2.365)
    line(c, f, RHO_NINE, HEIGHT_NINE, -0.36, 0.86)
    where = {("p", "Cl"): "right", ("p", "F"): "left", ("m", "Cl"): "right", ("m", "NO2"): "left", ("", "H"): "right", ("p", "CH3"): "left",
             ("p", "NO2"): "left"}
    for p, g, s, v in esters():
        dot(c, f, s, v, name(p, g), where.get((p, g), "right"), gap=6)
    q = f(0.42, 0.45)
    say(c, *q, r"slope $\rho = 2.48 \pm 0.11$", "accent", "right")
    say(c, q[0], q[1] - 0.5, "nine esters, 30 °C", "mutedtext", "right")
