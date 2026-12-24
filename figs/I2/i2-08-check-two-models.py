"""I2, Chapter 8, fig:mlo-check-models. Five questions for the check: which model do you take?"""

from _i2_08 import page
from chb.figlib import FULL, figure

QUESTIONS = (("A", "How many levels has a", "square complex?"), ("B", "Why is the gap with fluoride", "smaller than with cyanide?"), ("C", "Is an ion with d$^8$ drawn", "to a magnet?"), ("D", "Why is C to O longer in", r"$\mathrm{Cr(CO)_6}$ than free?"),
             ("E", "How much energy frees", "one ligand?"), ("F", "Which electrons are lifted", "by red light?"))


@figure("i2-08-check-two-models", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Six cards with questions. A: how many levels has a square complex? B: why is the gap with fluoride smaller than with cyanide? C: is an ion with d8 drawn to a magnet? D: why is C to O longer in chromium hexacarbonyl than free? "
            "E: how much energy frees one ligand? F: which electrons are lifted by red light?")
def check_two_models(c):
    page(c, FULL, 1.75)
    for k, (letter, one, two) in enumerate(QUESTIONS):
        x, y = 0.15 + 4.42 * (k % 3), 2.35 - 2.15 * (k // 3)
        c.rounded_rect(x, y, x + 4.25, y + 1.95, 0.12, color="muted", width=1.0, fill="white")
        c.text((x + 0.35, y + 1.65), rf"\textbf{{{letter}}}", gap=0)
        c.text((x + 2.12, y + 1.08), r"\strut " + one, gap=0)
        c.text((x + 2.12, y + 0.48), r"\strut " + two, gap=0)
