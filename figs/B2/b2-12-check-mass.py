"""B2, Chapter 12: four statements about the atoms."""

from _b2_12 import arrow, ch2o, co2, o2, page, panel, water, words

from chb.figlib import FULL, figure

H = 4.3


@figure("b2-12-check-mass", size=(FULL, H), aspect="auto", kind="particles",
        alt="Four rows. A: both atoms of O2 come from two waters. B: one atom of O2 comes from carbon dioxide and one from water. C: the two hydrogen atoms of CH2O come from water. "
            "D: the oxygen atom of the new water comes from carbon dioxide. Rings mark the atoms that are meant.")
def statements(c):
    page(c, FULL, H)
    rows = (("A", "Both atoms of the O₂ come from water."), ("B", "The O₂ has one atom from CO₂ and one from water."),
            ("C", "The two H of CH₂O come from water."), ("D", "The O of the new water comes from CO₂."))
    for k, (name, t) in enumerate(rows):
        y1 = 10.85 - 2.7 * k
        panel(c, 0.1, y1 - 2.55, 13.35, y1, "muted", 0.97)
        words(c, 0.45, y1 - 0.35, name)
        words(c, 0.95, y1 - 0.35, t, pos="right")
        y = y1 - 1.55
        co2(c, 1.7, y, (False, name in "BD"))
        water(c, 3.6, y, name in "AB", name == "C")
        water(c, 5.0, y, name == "A")
        arrow(c, (6.1, y), (7.3, y), width=1.3)
        ch2o(c, 8.4, y - 0.1, name == "C")
        o2(c, 10.3, y, (name in "AB",) * 2)
        water(c, 12.1, y, name == "D")
