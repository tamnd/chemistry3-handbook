"""T3, Chapter 3, fig:cta-three-views. A tablet that fizzes: what one sees, what the particles do, and the sum of formulas."""

from _t3 import GONE, GREY, MASS, WATER, page, says, tint, words

from chb.figlib import figure


def ball(c, x, y, r, colour, letter=""):
    c.circle((x, y), r, fill=tint(colour, 0.55), color=colour, width=0.8)
    if letter:
        c.text((x, y), letter, size="footnotesize")


@figure("t3-03-three-views-a-reaction-with-waste", size=(5.3, 3.5), kind="three-views",
        alt="Three boxes. You see: a glass of water with a tablet at the bottom and bubbles that rise and leave. The particles: one large body with three sodium ions stays in the water, three molecules of carbon dioxide and three of water leave it. The symbols: citric acid and three sodium hydrogencarbonate give sodium citrate, and three carbon dioxide and three water in ochre. Below: 444 grams go in, 258 are product, 186 leave.")
def views(c):
    page(c, 5.3, 3.5)
    for x0, x1, t in ((0.2, 3.9, "you see"), (4.15, 13.25, "the particles")):
        c.rounded_rect(x0, 3.0, x1, 8.6, 0.15, color=GREY, width=0.8)
        words(c, (x0 + x1) / 2, 8.25, t)
    # the glass
    c.polygon([(0.98, 3.5), (3.12, 3.5), (3.2, 6.5), (0.9, 6.5)], fill=tint(WATER, 0.85), color=None)
    c.path([(0.85, 7.4), (0.98, 3.45), (3.12, 3.45), (3.25, 7.4)], width=1.3)
    c.rounded_rect(1.55, 3.55, 2.55, 3.95, 0.1, fill=tint(MASS, 0.6), color=MASS, width=0.9)
    for x, y, r in ((1.6, 4.3, 0.06), (1.95, 4.6, 0.08), (2.35, 4.25, 0.07), (1.75, 5.1, 0.1), (2.3, 5.3, 0.09), (2.0, 5.8, 0.11), (1.55, 6.1, 0.1), (2.55, 6.2, 0.11), (1.9, 6.9, 0.07), (2.35, 7.1, 0.06), (1.6, 7.3, 0.05)):
        c.circle((x, y), r, fill="white", color=GONE, width=0.9)
    # the particles
    c.rounded_rect(4.75, 5.0, 6.75, 6.6, 0.5, fill=tint(MASS, 0.75), color=MASS, width=1.1)
    words(c, 5.75, 5.8, ["citrate", "3 minus"], colour="ink")
    for x, y in ((4.6, 4.35), (5.75, 4.2), (6.9, 4.35)):
        ball(c, x, y, 0.33, MASS, "Na$^{+}$")
    for i, y in enumerate((7.3, 5.75, 4.2)):
        ball(c, 9.2, y, 0.2, "#B91C1C")
        ball(c, 9.85, y, 0.2, "#B91C1C")
        ball(c, 9.52, y, 0.22, "#111111")
        ball(c, 12.0, y, 0.22, "#B91C1C")
        ball(c, 11.82, y - 0.25, 0.13, GREY)
        ball(c, 12.18, y - 0.25, 0.13, GREY)
    c.arrow((7.35, 5.75), (8.6, 5.75), color=GONE, width=1.4)
    words(c, 5.75, 7.3, "this stays", colour=MASS)
    words(c, 9.52, 3.4, "gas", colour=GONE)
    words(c, 12.0, 3.4, "water", colour=GONE)
    # the symbols
    c.rounded_rect(0.2, 0.75, 13.25, 2.75, 0.15, color=GREY, width=0.8)
    c.text((6.72, 2.2), r"$\mathrm{C_6H_8O_7 + 3\,NaHCO_3 \rightarrow Na_3C_6H_5O_7} + {\color[HTML]{8F5B00}\mathrm{3\,CO_2 + 3\,H_2O}}$", box=(10.5, 0.5))
    words(c, 2.6, 1.25, "444 g go in")
    words(c, 6.9, 1.25, "258 g are product", colour=MASS)
    words(c, 11.1, 1.25, "186 g leave", colour=GONE)
    says(c, 13.2, 0.35, "computed for one mole of citric acid")
