"""O1, Preface, fig:o1-five-questions. The five questions as gates, and beneath each one the answer for hydroxide and bromomethane."""

from _o1 import STRUT
from _o1_08 import table
from _o1_14 import GATES, page
from _o1_ideas import INKS, gates

from chb.figlib import FULL, figure

H = 2.45
HILL = 4.184 * float(next(r["e_kcal_per_mol"] for r in table("rates-1946", "arrhenius") if r["bromide"] == "bromomethane"))
ANSWERS = [["three lone pairs", "on oxygen"], ["to carbon,", "beside bromine"], ["a stable", "bromide ion"],
           ["only from the", "back of bromine"], ["one pass,", f"{HILL:.0f} kJ/mol"]]


@figure("o1-00-five-questions", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A path with five gates, and an answer for hydroxide and bromomethane under each. Electrons: which pairs are rich? Those on oxygen, "
            "with three lone pairs and one minus charge. Places: where can a pair go? To the carbon atom with the bromine. Charges: what is left behind? A bromide "
            "ion, which is stable. Shape: can the ends meet? Only from behind, away from bromine. Hill: which pass is the "
            f"lowest? There is one pass, {HILL:.0f} kJ/mol high.")
def five_questions(c):
    page(c, FULL, H)
    at = gates(c, 0.0, 12.95, 4.45, [["which pairs", "are rich?"], ["where can", "a pair go?"], ["what is", "left behind?"],
                                     ["can the two", "ends meet?"], ["which pass", "is lowest?"]], INKS, words=list(GATES))
    c.segment((0.1, 1.72), (13.1, 1.72), color="light", width=0.8)
    for x, lines in zip(at, ANSWERS, strict=True):
        for i, t in enumerate(lines):
            c.text((x, 1.15 - 0.42 * i), STRUT + t, size="small")
