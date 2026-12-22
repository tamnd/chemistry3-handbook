"""F2, Chapter 2, fig:lbl-label-anatomy. A full label with its six parts. The supplier is not a real one."""

from _f2_label import card, left, number, pictures

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-02-label-anatomy", size=(FULL, 3.3), kind="drawing",
        alt="A label for acetone with six numbered parts. 1 name and number: Acetone, CAS 67-64-1. 2 pictures: flame and exclamation mark. 3 "
            "signal word: Danger. 4 hazard statements: Highly flammable liquid and vapour. Causes serious eye irritation. May cause drowsiness "
            "or dizziness. Repeated exposure may cause skin dryness or cracking. 5 precautions: Keep away from heat, hot surfaces, sparks, open "
            "flames and other ignition sources. No smoking. Use only outdoors or in a well-ventilated area. Wear eye protection. 6 supplier: "
            "name, address, telephone.")
def anatomy(c):
    c.view(0, 13.4, 0, 8.35)
    card(c, 0.45, 0.1, 9.3, 8.25)
    left(c, 0.95, 7.65, "Acetone", size="LARGE")
    left(c, 4.6, 7.62, "1 L, CAS 67-64-1", size="normalsize")
    pictures(c, 0.9, 6.0, 1.0, ["GHS02", "GHS07"])
    left(c, 5.75, 6.0, "Danger", size="LARGE")
    left(c, 0.95, 4.55, ["Highly flammable liquid and vapour.", "Causes serious eye irritation. May cause drowsiness", "or dizziness. Repeated exposure may cause skin",
                        "dryness or cracking."])
    left(c, 0.95, 2.6, ["Keep away from heat, hot surfaces, sparks, open flames", "and other ignition sources. No smoking. Use only outdoors",
                       "or in a well-ventilated area. Wear eye protection."])
    left(c, 0.95, 0.65, "Supplier: name, address, telephone")
    parts = [(7.65, "name and number"), (6.0, "pictograms"), (6.0, "signal word"), (3.92, "hazard statements, H"), (2.18, "precautionary", "statements, P"),
             (0.65, "supplier")]
    number(c, (0.45, 7.65), 1)
    number(c, (0.45, 6.0), 2)
    number(c, (5.42, 6.0), 3)
    number(c, (0.45, 3.92), 4)
    number(c, (0.45, 2.18), 5)
    number(c, (0.45, 0.65), 6)
    for i, (y, *words) in enumerate(parts):
        y = {1: 6.3, 2: 5.55}.get(i, y)
        number(c, (9.85, y), i + 1)
        left(c, 10.2, y, words, size="small")
