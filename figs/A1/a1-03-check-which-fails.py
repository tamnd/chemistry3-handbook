"""A1, Chapter 3, fig:std-check-fails. Three substances with six empty boxes for each."""

from _a1_03 import STRUT, heap, page, saucer

from chb.figlib import FULL, figure

WISHES = ("pure", "a known formula", "still in the air", "heavy", "soluble", "one reaction")


@figure("a1-03-check-which-fails", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="Three saucers with powders: sodium hydroxide, iodine and sugar. Under each stand the six wishes, pure, a known formula, still in the air, heavy, soluble, one "
            "reaction, each with an empty box.")
def fails(c):
    page(c, FULL, 2.25)
    for k, (name, fill, edge, mass) in enumerate((("sodium hydroxide", "#FBFAF5", "#8B8B80", "40.00 g/mol"), ("iodine", "#4B4453", "#1F1B24", "253.81 g/mol"),
                                                  ("sugar", "#FFFFFF", "#9CA3AF", "342.30 g/mol"))):
        x = 0.1 + 4.5 * k
        c.rounded_rect(x, 0.1, x + 4.25, 5.6, 0.14, fill="#FAFAF9", color="muted", width=0.8)
        heap(c, x + 1.0, saucer(c, x + 1.0, 4.35, 1.6), 1.05, 0.5, fill=fill, edge=edge, seed=k + 3)
        c.text((x + 4.12, 5.15), STRUT + name, pos="left")
        c.text((x + 4.12, 4.65), STRUT + mass, pos="left", color="mutedtext")
        for j, w in enumerate(WISHES):
            y = 3.75 - 0.62 * j
            c.polygon([(x + 0.4, y - 0.18), (x + 0.76, y - 0.18), (x + 0.76, y + 0.18), (x + 0.4, y + 0.18)], fill="white", color="ink", width=0.9)
            c.text((x + 1.0, y), STRUT + w, pos="right")
