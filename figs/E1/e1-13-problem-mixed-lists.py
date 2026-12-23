"""E1, Chapter 13, the figure of exr:cla-three-lists. Three lists without a name."""

from _e1 import page
from _e1_13 import GREY
from _e1_label import pack

from chb.figlib import FULL, figure

LISTS = (("A", "", ("anionic surfactants", r"5\,\% or over, but", r"less than 15\,\%", "perfume", "Limonene", "preservative")),
         ("B", "Ingredients:", ("Aqua, Glycerin,", "Cetearyl Alcohol,", "Urea, Parfum,", "Phenoxyethanol,", "Citral")),
         ("C", "Ingredients:", ("water, onions", r"(31\,\%), \textbf{wheat} flour,", r"cream (\textbf{milk}), salt,", r"yeast extract, \textbf{celery}", "seed, pepper")))


@figure("e1-13-problem-mixed-lists", size=(FULL, 1.95), kind="drawing",
        alt="Three packs called A, B and C. A: anionic surfactants 5 percent or over but less than 15 percent, perfume, Limonene, preservative. B: Aqua, Glycerin, "
            "Cetearyl Alcohol, Urea, Parfum, Phenoxyethanol, Citral. C: water, onions 31 percent, wheat flour, cream from milk, salt, yeast extract, celery seed, "
            "pepper, with wheat, milk and celery in bold.")
def lists(c):
    page(c, FULL, 1.95)
    for k, (name, head, lines) in enumerate(LISTS):
        pack(c, 0.3 + 4.4 * k, 0.3, 4.05, 4.3, name, lines, GREY, head=head)
