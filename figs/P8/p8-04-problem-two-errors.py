from _p8_04 import ATTRACT, EDGE, FULL, GREY, curve, figure, page, plot, words

COLOURS = "real"


@figure("p8-04-problem-two-errors", size=(0.8 * FULL, 2.7), kind="graph",
        alt="A map. Across is the share of the fats that was taken out, from 0 to 1. Up is the area for each molecule at the reading, from 0.4 to "
            "1.6 square nanometres. Three falling curves join the places where the ratio of film to cell is 1, 2 and 3.")
def errors(c):
    page(c, 0.8 * FULL, 2.7)
    at = plot(c, (1.2, 1.15, 9.4, 5.9), (0, 1), (0, 1.6), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 0.4, 0.8, 1.2, 1.6],
              xlabel="share taken out", ylabel="area for each molecule, nm²")
    for v in (0.2, 0.4, 0.6, 0.8, 1):
        c.segment(at(v, 0), at(v, 1.6), color=GREY, width=0.4, dash="dotted")
    for v in (0.4, 0.8, 1.2, 1.6):
        c.segment(at(0, v), at(1, v), color=GREY, width=0.4, dash="dotted")
    for ratio, colour, width, f in ((1, EDGE, 1.6, 0.27), (2, ATTRACT, 2.2, 0.47), (3, EDGE, 1.6, 0.74)):
        curve(c, at, lambda q, k=ratio: k * 0.65 / (2 * q), ratio * 0.65 / 3.2, 1, colour, width)
        u, v = at(f, ratio * 0.65 / (2 * f))
        words(c, u + 0.12, v + 0.3, f"ratio {ratio}", pos="right", colour=colour)
