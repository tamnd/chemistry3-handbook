"""T1, Chapter 9, Section 5. The ammonia loop with the book of the moles and the book of the heat. The amounts are those of table E of the plan, for a purge with 10 percent of argon."""

from _t1_09 import ENERGY, FULL, GONE, HEIGHT, LOOP, METAL, ROUND, arrow, figure, page, rect, tint, words

H = 2.7


@figure("t1-09-loop-with-its-heat", size=(FULL, H), kind="drawing",
        alt="The ammonia loop for 100 moles of fresh gas. Boxes: mixer, reactor, cooler that takes the ammonia out. Fresh gas 100 moles go into the mixer, 490 moles enter the reactor, 445 leave it, and 45 moles of ammonia leave the cooler. A violet arrow takes 390 moles back to the mixer, and 10 moles leave as purge. A thick wavy red arrow goes out of the reactor only: 2066 kilojoules of the reaction.")
def way(c):
    page(c, FULL, H)
    row = LOOP[10]
    assert [round(row["recycle"]), round(row["ammonia"]), round(row["purge"]), round(sum(row["before"].values())), round(sum(row["after"].values()))] == [390, 45, 10, 490, 445]
    assert round(45 * -HEIGHT["NH3"]) == 2066
    y = 3.2
    for x, w, name in ((2.9, 1.7, "mixer"), (6.7, 2.2, "reactor"), (10.6, 1.8, "cooler")):
        rect(c, x - w / 2, y - 0.65, x + w / 2, y + 0.65, width=1.3, fill=tint(ENERGY if name == "reactor" else METAL, 0.8))
        words(c, x, y, name)
    arrow(c, [(0.2, y), (2.0, y)], "mass")
    words(c, 1.0, y + 0.55, ["fresh", "100"], line=0.4)
    arrow(c, [(3.8, y), (5.55, y)], "mass")
    words(c, 4.65, y + 0.3, "490")
    arrow(c, [(7.85, y), (9.65, y)], "mass")
    words(c, 8.75, y + 0.3, "445")
    arrow(c, [(11.55, y), (13.2, y)], "mass")
    words(c, 12.4, y + 0.55, ["NH₃", "45"])
    arrow(c, [(10.6, y + 0.7), (10.6, 5.5), (2.9, 5.5), (2.9, y + 0.75)], "round")
    words(c, 6.7, 5.8, "round again: 390", colour=ROUND)
    arrow(c, [(10.6, 5.5), (12.6, 5.5)], "gone")
    words(c, 11.7, 5.85, "purge 10", colour=GONE)
    arrow(c, [(6.7, y - 0.7), (6.7, 0.75)], "energy", width=2.6)
    words(c, 7.05, 1.5, ["heat of the reaction:", "2066 kJ"], pos="right", colour=ENERGY)
    words(c, 0.2, 0.4, "black: moles", pos="right", colour="mutedtext")
