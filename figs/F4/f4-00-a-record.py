"""F4, How to look a substance up, fig:f4-a-record. The record of caffeine in PubChem, its fields and who wrote each of them.

Read on 2026-12-23 in the section "Names and Identifiers" of compound 2519. The page is drawn, not copied."""

from _f4_skel import skeleton
from _f4_tags import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
HIGH = 3.45
BLUE = "#1D4ED8"
ROWS = [("Name by the rules", "1,3,7-trimethylpurine-2,6-dione", False, MARK),
        ("Formula", r"\mathrm{C_{8}H_{10}N_{4}O_{2}}", True, MARK),
        ("SMILES", r"\texttt{CN1C=NC2=C1C(=O)N(C(=O)N2C)C}", False, MARK),
        ("InChIKey", "RYYVLZVUVIJVGH-UHFFFAOYSA-N", False, MARK),
        ("CAS", "58-08-2", False, COUNT),
        ("Deprecated CAS", "71701-02-5, 95789-13-2", False, COUNT),
        ("Synonyms", "guaranine, 1,3,7-trimethylxanthine and 456 more", False, BLUE),
        ("Removed synonyms", "269 names that failed a test", False, BLUE)]
WHO = [(0, 3, MARK, ("a program,", "from the drawing")), (4, 5, COUNT, ("a register, by way", "of several lists")),
       (6, 7, BLUE, ("the people who", "sent it in"))]


@figure("f4-00-a-record", size=(FULL, HIGH), aspect="auto", kind="map",
        alt="A drawn page with the title Caffeine and a skeletal formula at the top. Under it are eight fields. A bracket on the right says "
            "where they come from. Name by the rules, formula, SMILES and InChIKey: a program made them from the drawing. The CAS number "
            "58-08-2 and two deprecated ones: a register, by way of several lists. The 458 synonyms and the 269 removed ones: the people "
            "who sent them in.")
def a_record(c):
    page(c, FULL, HIGH)
    c.fixed = 1.0
    wide, dy, top = 9.9, 0.71, 5.4
    c.rounded_rect(0.05, 0.05, wide, 8.65, 0.12, fill="white", color="muted", width=0.9)
    c.text((0.3, 8.0), STRUT + r"\textbf{Caffeine}", pos="right", gap=0)
    c.text((0.3, 7.4), STRUT + "compound 2519", pos="right", gap=0, color="mutedtext")
    c.text((0.3, 6.8), STRUT + "the drawing", pos="right", gap=0, color=MARK)
    skeleton(c, molecules.structure("structures/caffeine.yaml"), (6.4, 7.25), 0.55)
    for k, (head, words, math, colour) in enumerate(ROWS):
        y = top - dy * k
        c.rounded_rect(0.2, y - 0.31, wide - 0.15, y + 0.31, 0.06, fill=tint(colour, 0.92), color=None)
        c.text((0.3, y), STRUT + head, pos="right", gap=0, color=colour, size="small")
        c.label((3.12, y), words if math else STRUT + words, pos="right", gap=0, math=math, size="small")
    for a, b, colour, words in WHO:
        up, low = top - dy * a + 0.28, top - dy * b - 0.28
        c.path([(wide + 0.1, up), (wide + 0.3, up), (wide + 0.3, low), (wide + 0.1, low)], color=colour, width=1.1)
        for i, w in enumerate(words):
            c.text((wide + 0.45, (up + low) / 2 + 0.23 - 0.46 * i), STRUT + w, pos="right", gap=0, color=colour, size="small")
    c.text((wide + 0.45, 7.25 + 0.23), STRUT + "a person or a firm", pos="right", gap=0, color="mutedtext", size="small")
    c.text((wide + 0.45, 7.25 - 0.23), STRUT + "drew it first", pos="right", gap=0, color="mutedtext", size="small")
