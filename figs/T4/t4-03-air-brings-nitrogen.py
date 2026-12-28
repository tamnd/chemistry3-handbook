"""T4, Chapter 3, Section 4. Air for the second reactor, so that three hydrogen meet one nitrogen."""

from _t4_03 import FULL, GREY, MASS, REFORM, figure, page, says, stream, unit, words

H = 2.35
O2 = 4 / (2 + 3 * 79 / 21)                                  # hydrogen 4 - 2 a is three times the nitrogen, 79/21 a
N2 = O2 * 79 / 21


@figure("t4-03-air-brings-nitrogen", size=(FULL, H), kind="drawing",
        alt="A row of boxes. One mole of methane with steam goes through tubes in a fire. In a second vessel air comes in: 0.30 mole of oxygen, which burns, and 1.13 mole of nitrogen, which only passes through. After the shift, and after carbon dioxide is taken out, 3.40 moles of hydrogen and 1.13 moles of nitrogen are left, three to one.")
def way(c):
    page(c, FULL, H)
    h2 = 4 - 2 * O2
    assert (round(O2, 2), round(N2, 2), round(h2, 2)) == (0.30, 1.13, 3.40) and abs(h2 / N2 - 3) < 1e-9
    y = 2.6
    a = unit(c, 3.5, y, ["tubes", "in a fire"], w=1.9, h=1.2)
    b = unit(c, 6.3, y, ["fire", "inside"], w=1.7, h=1.2, colour=REFORM, strong=True)
    d = unit(c, 9.2, y, ["shift,", "CO₂ out"], w=1.9, h=1.2)
    stream(c, (0.3, y), a)
    stream(c, a, b)
    stream(c, b, d)
    stream(c, d, (13.2, y))
    words(c, 1.35, y + 0.75, ["1 CH₄", "and steam"], colour=MASS)
    stream(c, (6.3, 4.6), b)
    words(c, 6.3, 5.25, f"air: {O2:.2f} O₂ and {N2:.2f} N₂", colour=MASS)
    words(c, 11.8, y + 0.75, [f"{h2:.2f} H₂", f"{N2:.2f} N₂"], colour=MASS)
    words(c, 11.8, y - 0.45, "3 to 1", colour=REFORM)
    words(c, 6.3, 1.45, "O₂ burns, N₂ passes", colour=GREY)
    says(c, 13.3, 0.35, "computed: moles for one mole of methane, all of it used")
