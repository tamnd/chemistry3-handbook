"""F4, Chapter 12, fig:smi-twins. Cisplatin and its trans form: the bonds to platinum are cut, one key, two CAS numbers."""

from _f4_12 import MARK, MINUS, mono, page, tint
from _f4_complex import square

from chb.figlib import FULL, figure

COLOURS = "real"
KEY = "LXZZYRPGZAFOLE-UHFFFAOYSA-L"
TWINS = (("cis", ("Cl", "Cl", "NH3", "NH3"), "15663-27-1", 2.4), ("trans", ("Cl", "NH3", "Cl", "NH3"), "14913-33-8", 11.06))


@figure("f4-12-platinum-twins", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Left the cis form of the complex with platinum, two chlorides and two ammonias, right the trans form. Arrows from both go to one box in the middle with "
            "the key LXZZYRPGZAFOLE-UHFFFAOYSA-L. Under the two forms stand two CAS numbers, 15663-27-1 and 14913-33-8.")
def twins(c):
    page(c, FULL, 2.3)
    for name, ligands, cas, x in TWINS:
        square(c, x, 3.95, "Pt", ligands, s=1.35, r=0.4, m=0.36, frame=True)
        c.text((x, 2.3), rf"\strut \textit{{{name}}}", color=MARK)
        c.rounded_rect(x - 1.35, 1.05, x + 1.35, 1.7, 0.07, fill=tint(MINUS, 0.86), color=MINUS, width=1.0)
        c.text((x, 1.375), mono(cas))
        c.text((x, 0.65), r"\strut CAS number", color=MINUS)
        s = 1 if x < 6 else -1
        c.arrow((x + s * 1.75, 3.95), (x + s * 2.3, 3.95), color="muted", width=1.2)
    c.rounded_rect(4.75, 3.35, 8.71, 4.55, 0.07, fill=tint(MARK, 0.86), color=MARK, width=1.0)
    c.text((6.73, 4.2), mono(KEY[:15]))
    c.text((6.73, 3.7), mono(KEY[15:]))
    c.text((6.73, 3.0), r"\strut one key", color=MARK)
