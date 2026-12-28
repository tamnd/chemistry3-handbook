"""Q2, Chapter 1, fig:pln-button. The wrong picture of a machine that turns a molecule into its properties."""
from _q2_01 import BAD, ETHANOL, FULL, STRUT, card, ethanol, figure, lines, middle, page, tint


@figure("q2-01-error-properties-button", size=(FULL, 2.4), kind="drawing",
        alt="A machine with a slot on the left, into which a molecule of ethanol goes. On its front is one red button. On the right four paper slips come out: boiling point, colour, acidity, melting point. The whole is crossed out with a red line. "
            "Over the machine two grey dashed boxes are not connected to anything: a question, and a model.")
def button(c):
    page(c, FULL, 2.4)
    middle(c, ETHANOL, 12, 15, 0.55, (1.75, 2.1), ethanol())
    c.arrow((3.0, 2.1), (4.2, 2.1), width=1.6)
    c.rounded_rect(4.35, 0.6, 8.75, 3.7, 0.2, color="ink", fill=tint("#6B7280", 0.8), width=1.6)
    c.circle((6.55, 1.65), 0.55, color="ink", fill=BAD, width=1.2)
    lines(c, 6.55, 3.15, "ethanol inside")
    lines(c, 6.55, 0.88, "press here", color="muted")
    for i, words in enumerate(("boiling point", "colour", "acidity", "melting point")):
        y = 3.55 - 0.85 * i
        c.arrow((8.85, 2.15), (9.75, y), color="muted", width=0.9)
        card(c, 9.85, y - 0.32, 12.6, y + 0.32, color="ink", width=0.8)
        c.text((11.22, y), STRUT + words)
    for x, words in ((4.7, "a question"), (8.4, "a model")):
        card(c, x - 1.3, 4.8, x + 1.3, 5.6, color="muted", dash="dashed", width=1.0)
        c.text((x, 5.2), STRUT + words, color="muted")
    c.segment((4.0, 0.35), (9.3, 4.2), color=BAD, width=3.0)
