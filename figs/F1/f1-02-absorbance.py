"""F1, Chapter 2, fig:lgs-absorbance. Light through three equal glasses: a tenth, a hundredth, a thousandth."""

from _f1_02 import GREEN

from chb.figlib import FULL, figure, tint

COLOURS = "real"
LIGHT, GREY = "#E8B93A", "#6E7780"


@figure("f1-02-absorbance", size=(FULL, 1.9), kind="apparatus",
        alt="A lamp sends light from the left through three equal grey glasses. Before the first there is 100 per cent, after it 10, after "
            "the second 1, and after the third 0.1 per cent. Below, the absorbance is 0, 1, 2 and 3.")
def absorbance(c):
    y, half = 3.6, 1.1
    c.circle((0.2, y), 0.75, fill=tint(LIGHT, 0.3), color="ink", width=1.0)
    edges = [1.1, 5.6, 10.6, 15.6, 20.6]
    share = [100, 10, 1, 0.1]
    for i, (a, b) in enumerate(zip(edges, edges[1:], strict=False)):
        left = a if i == 0 else a + 0.9
        c.polygon([(left, y - half), (b, y - half), (b, y + half), (left, y + half)], fill=tint(LIGHT, (0.15, 0.72, 0.90, 0.97)[i]),
                  color="none", width=0)
        mid = (left + b) / 2
        assert abs(share[i] - 100 * 10 ** -i) < 1e-9
        c.label((mid, y), rf"{share[i]}\,\%", pos="center")
        c.label((mid, 0.7), str(i), pos="center", color=GREEN)
    for x in edges[1:4]:
        c.polygon([(x, y - 1.8), (x + 0.9, y - 1.8), (x + 0.9, y + 1.8), (x, y + 1.8)], fill=tint(GREY, 0.35), color="ink", width=0.9)
        c.text((x + 0.45, y + 2.0), "a tenth", pos="above", gap=1)
    c.label((1.0, 0.7), "A", pos="left", gap=0, color=GREEN)
