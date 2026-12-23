"""P4, Chapter 15, fig:clo-lab-rows. The jars of the lab and the two rows of cups."""

from _p4_15 import FORMED, FULL, GREY, USED, beaker, card, page, tint

from chb.figlib import figure


@figure("p4-15-lab-two-rows",
        size=(FULL, 2.8),
        aspect="auto",
        kind="apparatus",
        alt="Upper part: five jars with their names: V, vitamin C stock; I, iodine stock; A, for all glasses; thin peroxide; starch"
        " water. Lower part: four pairs of cups on white paper. In each pair one small cup is marked strong and one thin, and "
        "the places change from pair to pair. A phone on a stand films them.")
def lab_two_rows(c):
    page(c, FULL, 2.8)
    for x, name, words, fill in (
        (1.1, "V", ("vitamin C",), tint(GREY, 0.85)),
        (3.7, "I", ("iodine",), tint(FORMED, 0.35)),
        (6.3, "A", ("for all glasses",), tint(FORMED, 0.92)),
        (9.1, "thin", ("thin peroxide",), tint(USED, 0.85)),
        (11.9, "starch", ("starch water",), tint(GREY, 0.7)),
    ):
        beaker(c, x, 5.0, 1.5, 1.35, fill=fill)
        c.text((x, 5.45), name, pos="center")
        for i, w in enumerate(words):
            c.text((x, 4.6 - 0.5 * i), w, pos="center", color="muted")
    c.text((2.4, 5.6), "+", pos="center")
    c.path([(4.65, 5.6), (5.35, 5.6)], width=1.1, arrow="->")
    card(c, 0.15, 0.2, 10.9, 3.95, "light", "white")
    c.text((0.4, 3.6), "white paper", pos="right", gap=0, color="muted")
    for i in range(4):
        x = 1.6 + 2.6 * i
        order = ("strong", "thin") if i % 2 == 0 else ("thin", "strong")
        for j, w in enumerate(order):
            q = x + (j - 0.5) * 1.15
            beaker(c, q, 0.95, 0.95, 1.05, fill=tint(FORMED, 0.92))
            beaker(c, q, 2.3, 0.6, 0.65, fill=tint(USED, 0.4 if w == "strong" else 0.85))
            c.path([(q, 2.24), (q, 2.03)], color="muted", width=0.9, arrow="->")
            c.text((q, 0.6), w, pos="center", tick=True)
        c.text((x, 3.2), f"pair {i + 1}", pos="center")
    c.rounded_rect(12.0, 1.7, 12.7, 3.0, 0.08, color="ink", fill=tint("ink", 0.8), width=0.9)
    c.path([(12.35, 1.7), (12.35, 0.75)], width=1.2)
    c.segment((11.9, 0.75), (12.8, 0.75), width=1.4)
    c.text((12.35, 3.35), "phone", pos="center")
