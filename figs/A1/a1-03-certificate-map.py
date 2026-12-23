"""A1, Chapter 3, fig:std-certificate. The certificate of SRM 84L as a map with six fields. Our own drawing, shortened."""

from _a1_03 import BASE, GAS, INDICATOR, PRODUCT, SALT, STRUT, WRONG, page, paper, tint

from chb.figlib import FULL, figure

FIELDS = (("99.9934 \\%", 4.45, 5.0, 2.35, SALT, "the value"), ("$\\pm$ 0.0076 \\%", 6.95, 5.0, 2.35, WRONG, "the uncertainty"),
          ("$k = 2.04$, about 95 \\%", 5.6, 4.1, 4.6, BASE, "the factor"), ("test portions of more than 300 mg", 6.73, 3.2, 6.9, PRODUCT, "the portion"),
          ("ground, dried, cooled over a drying agent", 6.73, 2.3, 6.9, INDICATOR, "the drying"), ("valid until 1 April 2029", 5.6, 1.4, 4.6, GAS, "the date"))


@figure("a1-03-certificate-map", size=(FULL, 2.75), aspect="auto", kind="map",
        alt="A certificate with six coloured fields and their numbers: 1, the value 99.9934 percent; 2, the uncertainty 0.0076 percent; 3, the factor k of 2.04; 4, portions of more than 300 "
            "mg; 5, ground, dried and cooled over a drying agent; 6, valid until 1 April 2029.")
def certificate(c):
    page(c, FULL, 2.75)
    paper(c, 2.95, 0.1, 7.55, 6.75, fold=0.5)
    c.text((6.7, 6.4), STRUT + "\\textbf{SRM 84L}")
    c.text((6.7, 5.92), STRUT + "potassium hydrogen phthalate")
    c.segment((3.25, 5.62), (10.2, 5.62), color="#9CA3AF", width=0.8)
    for y in (0.8, 0.5):
        c.segment((3.25, y), (9.6 if y > 0.6 else 8.0, y), color="#D1D5DB", width=1.0)
    for k, (t, x, y, w, ink, name) in enumerate(FIELDS):
        c.rounded_rect(x - w / 2, y - 0.33, x + w / 2, y + 0.33, 0.08, fill=tint(ink, 0.85), color=ink, width=1.1)
        c.text((x, y), STRUT + t)
        left = k in (0, 2, 5)
        a, b = (x - w / 2, 2.6) if left else (x + w / 2, 10.85)
        yb = y
        c.segment((a, y), (b, yb), color=ink, width=0.9)
        s = -1 if left else 1
        c.circle((b + 0.24 * s, yb), 0.24, n=30, fill=ink, color=ink)
        c.text((b + 0.24 * s, yb), STRUT + f"\\textbf{{{k + 1}}}", color="white")
        c.text((b + 0.55 * s, yb), STRUT + name, pos="left" if left else "right", color=ink)
