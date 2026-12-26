"""F6, Chapter 4, fig:phg-fulhame-water. Water in the scheme of Fulhame: taken apart on the one side and made again on the other."""

from _f6_04 import COAL, FULL, GLASS, GREY, METAL, OXYGEN, SOURCE, WATER, card, figure, page, say, smooth, tint


@figure("f6-04-fulhame-water-goes-round", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A round. At the left a drop with the word water. An arrow with the word oxygen goes from it up to charcoal, which "
            "becomes fixed air. An arrow with the word hydrogen goes from it down to a calx, which becomes metal. From the calx an "
            "arrow goes to a second drop at the right, with the words: as much new water. A dashed arrow leads from the second drop "
            "back to the first.")
def fulhame_water_goes_round(c):
    page(c, FULL, 2.8)
    for x, words in ((2.0, "water"), (11.4, ["as much", "new water"])):
        drop = [(x, 5.0), (x + 0.35, 4.3), (x + 0.62, 3.65), (x + 0.45, 3.05), (x, 2.85), (x - 0.45, 3.05), (x - 0.62, 3.65), (x - 0.35, 4.3), (x, 5.0)]
        c.polygon(smooth(drop), color=GLASS, fill=tint(WATER, 0.4), width=1.2)
        say(c, x, 2.4, words, size="normalsize", lead=0.48)
    card(c, 5.0, 5.35, 8.6, 6.6, COAL, k=0.9)
    say(c, 6.8, 6.2, ["The charcoal takes it", "and becomes fixed air."], lead=0.46)
    card(c, 5.0, 1.75, 8.6, 3.0, METAL, k=0.85)
    say(c, 6.8, 2.6, ["The calx gives its own", "oxygen: it is metal again."], lead=0.46)
    c.arrow((2.75, 4.5), (4.85, 5.75), color=OXYGEN, width=1.9)
    say(c, 3.45, 5.55, "oxygen", color=OXYGEN, pos="left")
    c.arrow((2.75, 3.6), (4.85, 2.6), color=SOURCE, width=1.9)
    say(c, 4.0, 3.55, "hydrogen", color=SOURCE, pos="right")
    c.arrow((8.75, 2.6), (10.6, 3.5), color=SOURCE, width=1.9)
    say(c, 9.2, 4.2, ["hydrogen", "and oxygen"], color=SOURCE, lead=0.44)
    c.path([(11.4, 1.35), (11.4, 0.75), (2.0, 0.75), (2.0, 1.95)], color=GREY, width=1.3, dash="dashed", arrow="->")
    say(c, 6.7, 0.4, "and the round can begin again", color=GREY)
