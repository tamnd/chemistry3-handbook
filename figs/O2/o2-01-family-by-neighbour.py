"""O2, Chapter 1, fig:mov-family. Eight families, each R-C(=O)- with another partner."""

from _o2 import page, tint
from _o2_01 import S3, acyl, ink, say

from chb.figlib import FULL, figure

H = 2.55
ROWS = ((("H", "H"), "aldehyde"), (("R'", "C"), "ketone"), (("OH", "O"), "carboxylic acid"), (("OR'", "O"), "ester"),
        (("NH_2", "N"), "amide"), (("SR'", "S"), "thioester"), (("Cl", "Cl"), "acyl chloride"), (("O", "O"), "acid anhydride"))


@figure("o2-01-family-by-neighbour", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Eight drawings in two rows. In each one a group R stands on the left of C=O. The partner on the right is H in an aldehyde, a second carbon group in a ketone, "
            "OH in a carboxylic acid, OR in an ester, NH2 in an amide, SR in a thioester, Cl in an acyl chloride, and an oxygen atom that goes on to a second C=O in an acid anhydride.")
def family(c):
    page(c, FULL, H)
    for k, (right, name) in enumerate(ROWS):
        x, y = 1.7 + 3.33 * (k % 4), 4.75 - 3.2 * (k // 4)
        c.rounded_rect(x - 1.6, y - 1.35, x + 1.6, y + 1.55, 0.12, color="light", width=0.8, fill="white")
        far = name == "acid anhydride"
        x0 = x - (0.6 if far else 0.05)
        c.circle((x0 + 0.62 + (0.12 if len(right[0]) > 1 else 0), y - 0.3), 0.36, color=None, fill=tint(ink(right[1]) if right[1] != "C" else "#6B7280", 0.86))
        _, _, _, b = acyl(c, x0, y + 0.06, right)
        if far:
            q = (b[0] + S3 * 0.72, b[1] + 0.36)
            c.segment((b[0] + 0.17, b[1] + 0.1), q, color="ink", width=0.9)
            for s in (-0.045, 0.045):
                c.segment((q[0] + s, q[1]), (q[0] + s, q[1] + 0.52), color="ink", width=0.9)
            c.label((q[0], q[1] + 0.72), "\\mathrm{O}", pos="center", color=ink("O"))
            c.segment(q, (q[0] + 0.45, q[1] - 0.26), color="ink", width=0.9)
            c.label((q[0] + 0.63, q[1] - 0.36), "\\mathrm{R}", pos="center")
        say(c, x, y - 1.03, name)
