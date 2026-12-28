"""Q2, Chapter 9, fig:spr-check-electrons. Eight questions for the reader."""

from _q2_09 import FIELD, FULL, GREY, page, rect, words

from chb.figlib import figure


@figure("q2-09-check-electrons-needed", size=(FULL, 2.7), kind="drawing",
        alt="A table with eight questions named A to H in two columns. A: how many neighbours has an atom in liquid argon. B: at which "
            "wavelength does benzene take in light. C: is butane straight or bent at 300 kelvin. D: how long is the bond of a molecule "
            "that nobody has made. E: how much does water shrink when it is squeezed a little. F: which bond of ethanol breaks first "
            "in a flame. G: how do 500 molecules of hexane pack in a layer. H: does an acid give its proton to ammonia.")
def fig(c):
    page(c, FULL, 2.7)
    left = ["How many neighbours has an atom", "of liquid argon?", "Where does benzene take in light?", "", "Is butane straight or bent at 300 K?", "",
            "How long is a kind of bond that", "nobody has made yet?"]
    right = ["How much does water shrink when", "you squeeze it a little?", "Which bond of ethanol breaks first", "in a flame?",
             "How do 500 molecules of hexane", "pack in a layer?", "Does acetic acid give its proton", "to ammonia?"]
    for j, (x, side) in enumerate(((0.35, left), (6.95, right))):
        for i in range(4):
            y = 5.15 - 1.5 * i
            rect(c, x, y, x + 6.2, y + 1.3, color=GREY, fill=FIELD, k=0.95)
            words(c, x + 0.4, y + 0.65, "ABCDEFGH"[4 * j + i], color=FIELD)
            two = [s for s in side[2 * i:2 * i + 2] if s]
            for k, s in enumerate(two):
                words(c, x + 0.8, y + 0.65 + 0.23 * (len(two) - 1) - 0.46 * k, s, pos="right")
