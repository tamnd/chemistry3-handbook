"""E2, Chapter 7: carbonic, sulfuric and nitric acid, and how many of their molecules give protons away in rain."""

from _e2_07 import FINE, FULL, GREY, STUFF, acid, card, figure, page, tint, words

H = 3.0
ACIDS = (("carbonic-acid", "carbonic acid", 1, 1, "one in seven gives a proton"), ("sulfuric-acid", "sulfuric acid", 7, 2, "each gives two"),
         ("nitric-acid", "nitric acid", 7, 1, "each gives one"))


@figure("e2-07-three-acids-of-the-air", size=(FULL, H), kind="structure",
        alt="Three cards, each with a Lewis structure and seven small balls in a row below it. Carbonic acid: one ball of the seven has given a proton away. Sulfuric acid: all seven have given two protons each. Nitric acid: all seven have given one proton each.")
def draw(c):
    page(c, FULL, H)
    for k, (record, name, giving, protons, said) in enumerate(ACIDS):
        x = 2.25 + 4.48 * k
        card(c, x - 2.12, 0.1, x + 2.12, 6.85)
        words(c, x, 7.2, name)
        acid(c, record, x, 4.75)
        c.segment((x - 1.8, 2.75), (x + 1.8, 2.75), color="light", width=0.8)
        for i in range(7):
            a = x + 0.54 * (i - 3)
            gives = i < giving if giving == 7 else i == 3
            c.circle((a, 1.3), 0.17, color=GREY, fill="white" if gives else tint(GREY, 0.55), width=1.0)
            for j in range(protons if gives else 0):
                c.circle((a, 1.85 + 0.36 * j), 0.11, color=STUFF, fill=STUFF, width=0.8)
        words(c, x, 0.55, said, size=FINE)
