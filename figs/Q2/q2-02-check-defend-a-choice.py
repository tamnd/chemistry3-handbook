"""Q2, Chapter 2, fig:lev-defend. Three choices with a reason, for the check question."""
from _q2_02 import FULL, INK, STRUT, card, figure, lines, page


@figure("q2-02-check-defend-a-choice", size=(FULL * 0.95, 2.45), kind="drawing",
        alt="Three cards. 1: the structure of hexane by PBE-D4/def2-SVP, because the same level gave a good structure for butane, which is known. 2: the pull between two water molecules by B3LYP/6-31G*, because everybody uses it. "
            "3: a reaction energy by B3LYP-D4/def2-TZVP for both sides, because the errors for similar reactions are known.")
def cards(c):
    page(c, FULL * 0.95, 2.45)
    says = (("The structure", "of hexane", "PBE-D4/def2-SVP", ("The same level gave", "a good structure for", "butane, which is", "known.")),
            ("The pull between two", "water molecules", "B3LYP/6-31G*", ("Everybody uses it.",)),
            ("The energy", "of a reaction", "B3LYP-D4/def2-TZVP", ("The same for both", "sides. I know its errors", "for similar reactions.")))
    for i, (a, b, name, why) in enumerate(says):
        x = 0.1 + 4.24 * i
        card(c, x, 0.1, x + 4.1, 6.1, color=INK, width=0.9)
        c.text((x + 0.35, 5.7), STRUT + str(i + 1), color="muted")
        lines(c, x + 2.05, 5.1, a, b)
        c.segment((x + 0.3, 4.2), (x + 3.8, 4.2), color="light", width=0.9)
        c.text((x + 2.05, 3.7), STRUT + name, color="#1D4ED8" if i else "#166534")
        c.segment((x + 0.3, 3.2), (x + 3.8, 3.2), color="light", width=0.9)
        lines(c, x + 2.05, 2.65, *why)
