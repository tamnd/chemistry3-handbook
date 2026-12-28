"""T4, Chapter 8: phosphorus from the mine to the sea"""

from _t4_08 import arrow, band, GREY, GYPSUM_INK, IRON_INK, page, panel, PHOSPHATE_INK, ROCK_INK, SALT_INK, says, tint, words

from chb.figlib import FULL, figure

H = 3.1


@figure("t4-08-phosphorus-one-way", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Bands from left to right, in million tonnes of phosphorus in a year. Dug: 17.5. Of it 14.9 become fertilizer. 14 reach the fields, and 8 more come from manure. Plants take up 12, and people eat 3. All that is eaten goes into the sewer. Grey arrows go down: into the heap, into the soil and the lakes, and into the sea.")
def f(c):
    page(c, FULL, H)
    s = 0.1
    y = 5.0
    boxes = ((0.3, "mine", ROCK_INK), (3.15, "works", GREY), (6.0, "field", IRON_INK), (8.85, "plate", PHOSPHATE_INK), (11.7, "sewer", SALT_INK))
    for x, name, ink in boxes:
        panel(c, x, y - 1.15, x + 1.45, y + 1.15, ink, k=0.88)
        words(c, x + 0.72, y, name, colour=ink)
    for (x, _, _), much in zip(boxes, (17.5, 14.9, 3.0, 3.0)):
        band(c, (x + 1.45, y), (x + 2.85, y), s * much, PHOSPHATE_INK)
        words(c, x + 2.15, y + 1.2, f"{much:g}", colour=PHOSPHATE_INK)
    for x, lines in ((3.87, ["the heap", "and other uses"]), (6.72, ["soil, rivers", "and lakes"]), (9.57, ["straw, animals,", "kitchen waste"]), (12.42, ["river and sea"])):
        arrow(c, [(x, y - 1.15), (x, 2.5)], "gone", width=1.3)
        words(c, x, 1.95, lines, colour=GREY)
    c.path([(8.6, 6.75), (6.72, 6.75), (6.72, 6.2)], color=IRON_INK, width=1.4, arrow="->")
    words(c, 8.75, 6.75, "manure from the animals: 8", pos="right", colour=IRON_INK)
    words(c, 1.0, 2.9, ["nothing comes", "back here"], colour=GREY)
    says(c, 13.3, 0.4, "measured and estimated, million tonnes of phosphorus in a year")
