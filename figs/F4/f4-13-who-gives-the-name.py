"""F4, Chapter 13, fig:wor-givers. Five kinds of names for one substance: who gives each one and who works with it."""

from _f4_world import STRUT, page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = (("systematic name", "\\emph{N}-(4-hydroxyphenyl)acetamide", "the rules", "chemists"),
        ("international name", "paracetamol", "a world office", "nearly everybody"),
        ("national name", "acetaminophen", "one country", "people there"),
        ("short form", "APAP", "habit", "small labels"),
        ("brand", "Zanzibrin", "one company", "shops"))


@figure("f4-13-who-gives-the-name", size=(FULL, 1.72), aspect="auto", kind="drawing",
        alt="A table with five rows. Systematic name, N-(4-hydroxyphenyl)acetamide: given by the rules, used by chemists. International "
            "name, paracetamol: a world office, nearly everybody. National name, acetaminophen: one country, people "
            "there. Short form, APAP: habit, small labels. Brand, Zanzibrin: one company, shops.")
def who_gives_the_name(c):
    page(c, FULL, 1.72)
    t = Table(c, [[STRUT + w for w in r] for r in ROWS], head=[STRUT + w for w in ("kind", "example", "who gives it", "who uses it")],
              widths=[2.8, 4.75, 2.65, 3.0], height=0.68, at=(0.03, 4.25), align="left", pad=0.12)
    t.tint(row=1)
