"""E1, Chapter 3, fig:tee-list. The list of an invented toothpaste with the job of each name."""

from _e1 import page, tint
from _e1_03 import STRUT

from chb.figlib import FULL, figure

JOBS = (("makes it soft", "#0284C7", ("Aqua",)), ("rubs", "#6B7280", ("Hydrated Silica",)), ("hold water", "#0F6868", ("Sorbitol", "Glycerin")),
        ("foams", "#B45309", ("Sodium Lauryl Sulfate",)), ("thickens", "#86198F", ("Cellulose Gum",)), ("helps the mineral back", "#15803D", ("Sodium Fluoride",)),
        ("give taste", "#BE123C", ("Aroma", "Sodium Saccharin")), ("makes it white", "#64748B", ("CI 77891",)))
assert len(JOBS) == 8 and sum(len(j[2]) for j in JOBS) == 10


@figure("e1-03-toothpaste-taken-apart", size=(FULL, 2.7), kind="map",
        alt="Ten names from a tube beside their eight jobs. Aqua makes it soft, Hydrated Silica rubs, Sorbitol and Glycerin hold water, Sodium Lauryl Sulfate foams, Cellulose "
            "Gum thickens, Sodium Fluoride helps the mineral back, Aroma and Sodium Saccharin give taste, CI 77891 makes it white.")
def apart(c):
    page(c, FULL, 2.7)
    c.text((0.4, 6.45), STRUT + "job", pos="right", gap=0, color="mutedtext")
    c.text((5.4, 6.45), STRUT + "names on the tube", pos="right", gap=0, color="mutedtext")
    for k, (job, colour, names) in enumerate(JOBS):
        y = 5.75 - 0.75 * k
        c.rounded_rect(0.2, y - 0.3, 4.5, y + 0.3, 0.08, color=colour, width=0.9, fill=tint(colour, 0.8))
        c.text((0.4, y), STRUT + job, pos="right", gap=0)
        c.segment((4.5, y), (5.2, y), color=colour, width=0.9)
        c.text((5.4, y), STRUT + ", ".join(names), pos="right", gap=0)
