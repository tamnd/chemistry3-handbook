"""O2, Chapter 6, fig:alp-check-enough. Four pairs of a C-H acid and a base for the check questions of Section 6.3."""

from _o2 import CENTRE, page
from _o2_01 import S3 as S
from _o2_01 import middle, say, shape, tag
from _o2_06 import PKA, panel

from chb.figlib import FULL, figure

H = 2.7
P = [(-S, -0.5), (0, 0), (0, 1), (S, -0.5)]
ACETONE = shape("propanone", "CC(=O)C", P)
ESTER = shape("ethyl acetate", "CC(=O)OCC", [*P, (2 * S, 0), (3 * S, -0.5)])
KETO_ESTER = shape("ethyl 3-oxobutanoate", "CC(=O)CC(=O)OCC", [*P, (2 * S, 0), (2 * S, 1), (3 * S, -0.5), (4 * S, 0), (5 * S, -0.5)])
ALDEHYDE = shape("ethanal", "CC(=O)[H]", P)
ROWS = (("A", ACETONE, 0.72, "acetone", "ethoxide", "ethanol"), ("B", KETO_ESTER, 0.56, "ethyl 3-oxobutanoate", "ethoxide", "ethanol"),
        ("C", ESTER, 0.72, "ethyl acetate", "amide base", "di(propan-2-yl)amine N-H"), ("D", ALDEHYDE, 0.72, "ethanal", "hydroxide", "water"))


@figure("o2-06-check-is-it-enough", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four fields, each with a molecule and a base. A: acetone 19.3 with ethoxide 15.9. B: ethyl 3-oxobutanoate 10.68 with ethoxide 15.9. C: ethyl acetate 25.6 with the amide base 36. D: ethanal 16.7 with hydroxide in water 14.")
def pairs(c):
    page(c, FULL, H)
    for k, (letter, m, bond, acid, base, partner) in enumerate(ROWS):
        x, y = 0.05 + 6.75 * (k % 2), 3.5 - 3.45 * (k // 2)
        panel(c, x, y, x + 6.6, y + 3.3)
        tag(c, letter, x + 0.35, y + 2.9)
        middle(c, m, x + 2.05, y + 1.85, bond)
        say(c, x + 2.05, y + 0.4, f"{PKA[acid][0]:g}", CENTRE)
        say(c, x + 4.0, y + 1.75, "+", "mutedtext")
        say(c, x + 5.3, y + 1.75, base, "#1D4ED8")
        say(c, x + 5.3, y + 0.4, "14.0" if partner == "water" else f"{PKA[partner][0]:g}", "#1D4ED8")
        if partner == "water":
            say(c, x + 5.3, y + 1.3, "in water", "#1D4ED8")
