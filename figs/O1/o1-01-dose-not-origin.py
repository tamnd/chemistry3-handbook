"""O1, Chapter 1, fig:car-dose. Eight pure substances by the signal word on the bottle, with a leaf for those from nature and a flask for those that people make."""

from _o1_01 import IN, OUT, STRUT, WRONG, page

from chb.figlib import FULL, figure, tint

COLOURS = "real"
LEAF, FLASK = "#3F6212", "#1D4ED8"
PLACES = (("no signal word", "#475569", (("sucrose", "in sugar cane", 1), ("sucralose", "a sweetener", 0), ("polyethylene", "in plastic bags", 0))),
          ("Warning", OUT, (("citric acid", "in lemons", 1), ("2-phenoxyethanol", "in hand creams", 0))),
          ("Danger", WRONG, (("methanoic acid", "in ants", 1), ("capsaicin", "in chillies", 1), ("vinyl chloride", "for making PVC", 0))))
assert sum(s[2] for _, _, p in PLACES for s in p) == 4 and sum(1 - s[2] for _, _, p in PLACES for s in p) == 4


def leaf(c, x, y):
    c.polygon([(x - 0.24, y - 0.2), (x - 0.2, y + 0.08), (x + 0.02, y + 0.23), (x + 0.26, y + 0.24), (x + 0.23, y - 0.02), (x + 0.06, y - 0.19)], fill="#84CC16", color=LEAF, width=0.9)
    c.segment((x - 0.3, y - 0.27), (x + 0.16, y + 0.15), color=LEAF, width=0.9)


def flask(c, x, y):
    c.polygon([(x - 0.07, y + 0.27), (x - 0.07, y + 0.05), (x - 0.25, y - 0.27), (x + 0.25, y - 0.27), (x + 0.07, y + 0.05), (x + 0.07, y + 0.27)], fill="white", color=FLASK, width=1.0)
    c.polygon([(x - 0.17, y - 0.11), (x - 0.25, y - 0.27), (x + 0.25, y - 0.27), (x + 0.17, y - 0.11)], fill="#93C5FD", color=FLASK, width=0.8)


@figure("o1-01-dose-not-origin", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three fields for the signal word of the pure substance. No signal word: sucrose with a leaf, sucralose and polyethylene with a flask. Warning: citric acid with a leaf, "
            "2-phenoxyethanol with a flask. Danger: methanoic acid and capsaicin with a leaf, vinyl chloride with a flask.")
def dose(c):
    page(c, FULL, 2.2)
    w = 4.35
    for k, (head, colour, some) in enumerate(PLACES):
        x = 0.1 + 4.46 * k
        c.rounded_rect(x, 0.75, x + w, 5.45, 0.14, fill=tint(colour, 0.94), color=colour, width=1.0)
        c.text((x + w / 2, 5.05), STRUT + (rf"\textbf{{{head}}}"), color=colour)
        for j, (name, where, natural) in enumerate(some):
            y = 4.2 - 1.25 * j
            (leaf if natural else flask)(c, x + 0.5, y - 0.2)
            c.text((x + 1.0, y), STRUT + name, pos="right", gap=0)
            c.text((x + 1.0, y - 0.43), STRUT + where, pos="right", gap=0, color="mutedtext")
    leaf(c, 3.3, 0.33)
    c.text((3.7, 0.33), STRUT + "from plants or animals", pos="right", gap=0, color=LEAF)
    flask(c, 8.3, 0.33)
    c.text((8.7, 0.33), STRUT + "made by people", pos="right", gap=0, color=FLASK)
    assert IN
