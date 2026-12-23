"""I1, Chapter 3, fig:fro-opening. Two bottles with invented names and one sentence on both."""

from _i1_03 import FINE, WRONG, bottle, card, lines, page

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-03-opening-two-warnings", size=(FULL, 2.55), kind="drawing",
        alt="Two plastic bottles with invented names, each beside its label. WHITE DAY is a chlorine bleach, with a blue cap. "
            "CLEAR TAP is a descaler with an acid, with a red cap. On both labels the same sentence is marked: Do not use "
            "together with other products. On the label of the bleach follows: May release dangerous gases (chlorine).")
def opening(c):
    page(c, FULL, 2.55)
    for x, name, what, colour, cap, more in (
            (0.15, "WHITE DAY", "chlorine bleach", "#BFD8EE", "#1F5FA8", ("May release dangerous", "gases (chlorine).")),
            (6.9, "CLEAR TAP", "descaler, contains acid", "#F3D9C4", "#B3261E", ("Rinse with much water.",))):
        bottle(c, x, 0.35, 2.05, 5.6, colour, cap)
        c.polygon([(x + 0.12, 1.0), (x + 1.93, 1.0), (x + 1.93, 3.3), (x + 0.12, 3.3)], fill="white", width=0.7)
        first, second = name.split()
        c.text((x + 1.02, 2.62), first, size=FINE)
        c.text((x + 1.02, 2.12), second, size=FINE)
        for k in range(3):
            c.segment((x + 0.35, 1.65 - 0.2 * k), (x + 1.7, 1.65 - 0.2 * k), width=0.8, color="muted")
        a, b = x + 2.35, x + 6.4
        card(c, a, 0.35, b, 5.95)
        c.path([(x + 1.93, 3.3), (a, 5.75)], color="muted", width=0.5)
        c.path([(x + 1.93, 1.0), (a, 0.5)], color="muted", width=0.5)
        c.text(((a + b) / 2, 5.5), name)
        c.text(((a + b) / 2, 4.95), what, size=FINE)
        c.segment((a + 0.2, 4.6), (b - 0.2, 4.6), width=0.6, color="muted")
        c.polygon([(a + 0.12, 2.55), (b - 0.12, 2.55), (b - 0.12, 4.35), (a + 0.12, 4.35)], fill="#FFF3BF", color=WRONG, width=1.1)
        lines(c, a + 0.3, 3.95, ("Warning! Do not use", "together with other", "products."), 0.5)
        lines(c, a + 0.3, 2.05, more, 0.5)
