"""F4, Chapter 13, fig:wor-six-labels. Citric acid on labels in six languages, after wikidatalabels2026."""

from _f4_skel import skeleton
from _f4_world import CJK, COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
ROWS = (("English", "citric", "acid"), ("Deutsch", "Citronen-", "säure"), ("français", "acide", "citrique"), ("polski", "kwas", "cytrynowy"),
        ("tiếng Việt", "axit", "citric"), (CJK % "日本語", CJK % "クエン酸", ""))


@figure("f4-13-six-labels-one-substance", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Six packets with the word for citric acid in English, German, French, Polish, Vietnamese and Japanese. Lines run from all of "
            "them to one box with the skeletal formula of citric acid, the code E 330, the CAS number 77-92-9 and the key "
            "KRKNYBCHXYNGOX-UHFFFAOYSA-N.")
def six_labels(c):
    page(c, FULL, 2.5)
    c.fixed = 1.0
    w = 2.05
    for i, (language, one, two) in enumerate(ROWS):
        x = 0.1 + 2.24 * i
        c.polygon([(x, 4.0), (x + w, 4.0), (x + w, 6.0), (x, 6.0)], fill="white", width=0.8)
        c.polygon([(x, 6.0), (x + 0.12, 6.2), (x + w - 0.12, 6.2), (x + w, 6.0)], fill=tint(MARK, 0.6), width=0.8)
        c.polygon([(x, 5.42), (x + w, 5.42), (x + w, 6.0), (x, 6.0)], fill=tint(MARK, 0.84), width=0.6)
        m = x + w / 2
        c.text((m, 5.7), STRUT + language, color=MARK, box=(1.4, 0.4))
        c.text((m, 4.98 if two else 4.75), STRUT + one, box=(1.8, 0.4))
        if two:
            c.text((m, 4.5), STRUT + two, box=(1.8, 0.4))
        c.segment((m, 4.0), (1.6 + 2.05 * i, 3.15), color="muted", width=0.9)
    c.rounded_rect(0.6, 0.15, 12.86, 3.15, 0.14, fill=tint(MARK, 0.93), color=MARK, width=1.0)
    skeleton(c, molecules.structure("structures/citric-acid.yaml"), (2.9, 1.65), 0.5)
    for k, (kind, words) in enumerate((("code for food", "E 330"), ("CAS number", "77-92-9"), ("InChIKey", "KRKNYBCHXYNGOX-"), ("", "UHFFFAOYSA-N"))):
        y = 2.7 - 0.68 * k
        c.text((5.6, y), STRUT + kind, pos="right", gap=0, color="mutedtext")
        c.text((8.2, y), STRUT + words, pos="right", gap=0, color=COUNT)
