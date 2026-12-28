"""O3, Chapter 14: distances of three models."""

from _o3_14 import distances, scan
from _o3_14_draw import FULL, page, axes, B, GREY, HELP, math, words, figure


@figure("o3-14-distances-of-three-models", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Above, bars for three distances. In the ion with its bridge C1 to C2 is 140, C1 to C6 is 182 and C2 to C6 is 182 "
            "pm. In the ion with a methyl group they are 141, 173 and 199 pm, and in norbornane 154, 154 and 249 pm. Below, "
            "the energy of the ion rises from 0 at 182 pm to 52 kJ/mol at 250 pm for the distance from C2 to C6.")
def distances_of_three_models(c):
    page(c, FULL, 3.6)
    d = distances()
    for x, name, say, ink in ((0.2, "bridged", "the ion with its bridge", B), (4.7, "methyl", "with a methyl group on C2", HELP), (9.2, "norbornane", "norbornane", GREY)):
        words(c, x, 8.8, say, ink, "right")
        for k, (n, t) in enumerate((("C1_C2", "C1 to C2"), ("C1_C6", "C1 to C6"), ("C2_C6", "C2 to C6"))):
            y = 8.25 - 0.52 * k
            w = 100 * d[name][n] / 250 * 1.85
            words(c, x, y, t, "mutedtext", "right")
            c.polygon([(x + 1.4, y - 0.15), (x + 1.4 + w, y - 0.15), (x + 1.4 + w, y + 0.15), (x + 1.4, y + 0.15)], fill=ink, color=None)
            words(c, x + 1.5 + w, y, f"{math.floor(100 * d[name][n] + 0.5)}", pos="right")
    words(c, 13.3, 6.7, "distances in pm", "mutedtext", "left")
    u, v = scan()
    at = axes(c, (1.3, 12.3, 1.3, 5.6), (175, 255), (0, 60), [180, 190, 200, 210, 220, 230, 240, 250], [0, 20, 40, 60], "distance from C2 to C6 in pm", "energy in kJ/mol")
    c.path([at(a, b) for a, b in zip(u, v, strict=True)], color=B, width=1.6)
    for a, b in zip(u, v, strict=True):
        c.circle(at(a, b), 0.09, fill="white", color=B, width=1.2, layer=6)
    words(c, at(182, 0)[0] + 0.1, at(182, 0)[1] + 0.75, "bridge", B)
    p = at(250, 52)
    words(c, p[0] - 0.25, p[1] + 0.2, "held at 250 pm: 52", B, "left")
