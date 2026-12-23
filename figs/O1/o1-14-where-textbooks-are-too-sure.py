"""O1, Chapter 14, fig:map-habit. Three sentences from habit, and the shares that were measured."""

from _o1_14 import page, words

from chb.figlib import FULL, figure, tint

H = 2.7
#        the sentence, the case, the shares of the stream that the sentence names and of the other one, their words
CASES = [("SN1 loses the hand.", "1-phenylethyl chloride in water", 70.0, ("turned", "kept")),
         ("A secondary bromide gives\nsubstitution.", "2-bromopropane and ethoxide, 55 °C", 21.0, ("exchange", "alkene")),
         ("A tertiary bromide and\na base give an ether.", "2-bromo-2-methylpropane and ethoxide", 0.0, ("ether", "alkene"))]


@figure("o1-14-where-textbooks-are-too-sure", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three sentences, each with a bar of 100 percent. SN1 loses the hand: for 1-phenylethyl chloride in water about 70 percent "
            "were turned and about 30 percent kept. A secondary bromide gives substitution: for 2-bromopropane and ethoxide 21 percent "
            "exchange and 79 percent alkene. A tertiary bromide and a base give an ether: nearly 100 percent alkene.")
def too_sure(c):
    page(c, FULL, H)
    x0, x1 = 5.5, 12.9
    for k, (say, case, share, (one, two)) in enumerate(CASES):
        y = 5.55 - 2.2 * k
        lines = say.split("\n")
        for i, t in enumerate(lines):
            words(c, 0.4, y + 0.42 * ((len(lines) - 1) / 2 - i), t, pos="right")
        words(c, x0, y + 0.75, case, "mutedtext", "right")
        m = x0 + share / 100 * (x1 - x0)
        for a, b, fill, name, part in ((x0, m, tint("accent", 0.55), one, share), (m, x1, tint("#B45309", 0.75), two, 100 - share)):
            if b - a < 0.05:
                continue
            c.polygon([(a, y - 0.4), (b, y - 0.4), (b, y + 0.4), (a, y + 0.4)], fill=fill, color="ink", width=0.6)
            value = "nearly 100" if part == 100 else f"{part:.0f}"
            text = f"{name} {'about ' if k == 0 else ''}{value} \\%"
            if b - a > 2.0:
                words(c, (a + b) / 2, y, text)
            else:
                words(c, a, y - 0.75, text, "mutedtext", "right")
