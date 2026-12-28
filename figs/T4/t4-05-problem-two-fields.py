"""T4, Chapter 5: two fields with the same harvest"""

from _t4_05 import figure, FULL, harvest, LEAF, NITROGEN, page, plot, rect, says, tint, words

H = 2.55


@figure("t4-05-problem-two-fields", size=(FULL, H), kind="graph", aspect="auto",
        alt="Two pairs of bars. Field A got 120 kg of nitrogen for each hectare and field B 225. Both have 90 kg in the harvest.")
def f(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.5, 8.6, 5.7), (0, 4), (0, 250), (), (0, 50, 100, 150, 200, 250), "", "nitrogen, kg per hectare")
    for k, (name, given) in enumerate((("field A", 120), ("field B", 225))):
        rect(c, *at(0.35 + 1.9 * k, 0), *at(1.05 + 1.9 * k, given), colour=NITROGEN, width=1.0, fill=tint(NITROGEN, 0.55))
        rect(c, *at(1.1 + 1.9 * k, 0), *at(1.8 + 1.9 * k, 90), colour=LEAF, width=1.0, fill=tint(LEAF, 0.5))
        words(c, *at(0.7 + 1.9 * k, given + 12), str(given), colour=NITROGEN)
        words(c, *at(1.45 + 1.9 * k, 102), "90", colour=LEAF)
        words(c, *at(1.08 + 1.9 * k, -22), name)
    rect(c, 9.4, 4.7, 9.9, 5.1, colour=NITROGEN, width=1.0, fill=tint(NITROGEN, 0.55))
    words(c, 10.1, 4.9, "put on", pos="right")
    rect(c, 9.4, 3.9, 9.9, 4.3, colour=LEAF, width=1.0, fill=tint(LEAF, 0.5))
    words(c, 10.1, 4.1, "in the harvest", pos="right")
    says(c, 13.4, 0.35, "invented for the problem")
