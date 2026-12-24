"""O2, Chapter 5, fig:acy-witness. The C=O band of four kinds of acyl compound on one ruler."""

from _o2_05 import OUT, PLACES, general, page, short, words

from chb.figlib import FULL, figure

H = 2.2
BANDS = (("amide", "amide", 1650), ("ester", "ester", 1735), ("ester", "ester of a phenol", 1775), ("anhydride", "anhydride", 1820))    # figs of A2, Chapter 10


@figure("o2-05-witness-from-the-spectrum", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A ruler from 1600 to 1850 per centimetre with four marks for the C=O band: amide 1650, ester 1735, ester of a phenol 1775, anhydride 1820. The general formula "
            "stands over each mark. An arrow under the ruler points to the left and says: more patient.")
def witness(c):
    page(c, FULL, H)
    y = 1.75

    def at(v):
        return 0.6 + 12.2 * (v - 1600) / 250
    c.path([(at(1600), y), (at(1850), y)], color="ink", width=0.8)
    for v in range(1600, 1851, 10):
        c.segment((at(v), y), (at(v), y - (0.16 if v % 50 == 0 else 0.08)), color="ink", width=0.6)
    for v in range(1600, 1851, 50):
        words(c, at(v), y - 0.42, str(v))
    words(c, 13.3, 0.35, r"C=O band in $\mathrm{cm^{-1}}$", pos="left")
    for kind, name, v in BANDS:
        x = at(v)
        c.segment((x, y), (x, y + 0.75), color="accent", width=2.2)
        words(c, x, y + 1.02, str(v), "accent")
        words(c, x, y + 1.48, name if "phenol" not in name else "phenol ester")
        if "phenol" in name:
            general(c, "[CH3:1][C:2](=[O:3])[CH3:4]", PLACES, x - 0.85, y + 2.65, {1: "R", 4: "OAr"}, {4: OUT}, bond=0.62)
        else:
            short(c, kind, x - 0.85, y + 2.65, OUT, bond=0.62)
    c.path([(6.3, 0.35), (0.6, 0.35)], color="ink", width=1.0, arrow="->")
    words(c, 6.45, 0.35, "more patient", pos="right")
