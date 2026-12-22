"""F4, Chapter 4, fig:cpx-medicine. Two labels: cisplatin and its trans form. The brand does not exist."""

from _f4_complex import page
from _f4_tags import COUNT, MARK, STRUT, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-one-is-a-medicine", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two labels with the same four lines. Formula: PtCl2(NH3)2 on both. Molar mass: 300.046 grams per mole on both. "
            "Name: cis-diamminedichloridoplatinum(II) on the left and trans- on the right. CAS number: 15663-27-1 on the left "
            "and 14913-33-8 on the right. Under the left: used against some cancers. Under the right: not a medicine.")
def one_is_a_medicine(c):
    page(c, FULL, 1.75)
    mass = 195.084 + 2 * 35.45 + 2 * (14.007 + 3 * 1.008)
    for x, name, cas, use in ((0.3, "cis", "15663-27-1", "used against some cancers"),
                              (6.95, "trans", "14913-33-8", "does not work as a medicine")):
        w, y, h = 6.2, 0.75, 3.45
        c.rounded_rect(x, y, x + w, y + h, 0.12, fill="white", width=1.0)
        c.polygon([(x + 0.08, y + h - 0.75), (x + w - 0.08, y + h - 0.75), (x + w - 0.08, y + h - 0.08), (x + 0.08, y + h - 0.08)],
                  fill=tint(MARK, 0.84), color=None)
        c.text((x + w / 2, y + h - 0.42), STRUT + rf"\textit{{{name}}}-diamminedichloridoplatinum(II)", size="footnotesize")
        for k, (left, right, own) in enumerate(((r"formula", r"$\mathrm{[PtCl_2(NH_3)_2]}$", False),
                                                ("molar mass", f"{mass:.3f} g/mol", False), ("CAS number", cas, True))):
            v = y + 2.2 - 0.75 * k
            c.text((x + 0.25, v), STRUT + left, pos="right", gap=0, color="mutedtext")
            c.text((x + w - 0.25, v), STRUT + right, pos="left", gap=0, color=COUNT if own else "ink")
        c.text((x + w / 2, 0.35), STRUT + use, color="mutedtext")
