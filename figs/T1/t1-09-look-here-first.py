"""T1, Chapter 9, Section 1. The box of the balance with its streams, and the two parts in the height of each stream."""

from _t1_09 import ENERGY, FULL, GREY, MASS, METAL, SMOKE, arrow, dotted_box, figure, page, rect, tint, words

H = 2.35


@figure("t1-09-look-here-first", size=(FULL, H), kind="drawing",
        alt="A box with an orange dotted line round it. Fuel and air come in on the left with 25 degrees Celsius, and smoke leaves on the right with 200 degrees. Beside each stream stand the two parts of its height: from the elements, and from 25 degrees. For the streams that come in the second part is nothing. A thick wavy red arrow leaves the box and is called heat, with a question mark.")
def way(c):
    page(c, FULL, H)
    rect(c, 4.75, 2.2, 8.75, 4.3, width=1.3, fill=tint(METAL, 0.75))
    words(c, 6.75, 3.5, "something reacts")
    words(c, 6.75, 3.05, "CH₄ + 2 O₂ → CO₂ + 2 H₂O")
    dotted_box(c, 4.4, 1.85, 9.1, 4.65)
    arrow(c, [(2.35, 3.9), (4.65, 3.9)], "mass")
    arrow(c, [(2.35, 2.6), (4.65, 2.6)], "mass")
    words(c, 3.3, 4.2, "fuel, 25 °C", colour=MASS)
    words(c, 3.3, 2.9, "air, 25 °C", colour=MASS)
    arrow(c, [(8.85, 3.25), (11.4, 3.25)], "gone")
    words(c, 10.4, 3.55, "smoke, 200 °C", colour=SMOKE)
    arrow(c, [(6.75, 2.1), (6.75, 0.55)], "energy", width=2.4)
    words(c, 7.05, 1.0, "heat out: how much?", pos="right", colour=ENERGY)
    for x, name, warm in ((1.2, "comes in", 0.0), (12.1, "goes out", 0.55)):
        words(c, x, 5.35, name, colour=GREY)
        rect(c, x - 0.35, 2.1, x + 0.35, 3.8, fill=tint(MASS, 0.65))
        words(c, x, 1.55, ["from the", "elements"], colour=MASS)
        if warm:
            rect(c, x - 0.35, 3.8, x + 0.35, 3.8 + warm, colour=ENERGY, fill=tint(ENERGY, 0.6))
            words(c, x, 4.65, "from 25 °C", colour=ENERGY)
        else:
            c.segment((x - 0.35, 3.8), (x + 0.35, 3.8), color=ENERGY, width=2.0)
            words(c, x, 4.25, ["from 25 °C:", "nothing"], colour=ENERGY)
