"""F4, Chapter 13, fig:wor-answer-abroad. The three substances of the Polish packet with drawings, codes and keys."""

from _f4_sixty import fitted
from _f4_world import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("kwas cytrynowy", "citric acid", "citric-acid", r"\mathrm{C_{6}H_{8}O_{7}}", "E 330", "KRKNYBCHXYNGOX"),
        ("wodorowęglan sodu", "sodium hydrogencarbonate", "hydrogencarbonate", r"\mathrm{NaHCO_{3}}", "E 500(ii)", "UIIMBOGNXHQVGW"),
        ("kwas L-askorbinowy", "ascorbic acid, vitamin C", "ascorbic-acid", r"\mathrm{C_{6}H_{8}O_{6}}", "E 300", "CIWBSHSKHKDKBQ"))


@figure("f4-13-answer-label-abroad", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="Three cards. Kwas cytrynowy: citric acid, C6H8O7, E 330, a molecule with three COOH groups and one OH. Wodorowęglan sodu: "
            "sodium hydrogencarbonate, NaHCO3, E 500(ii), a sodium ion and a hydrogencarbonate ion. Kwas L-askorbinowy: ascorbic acid, "
            "C6H8O6, E 300, a ring of five with four OH groups. Each card has the first block of the key.")
def answer_label_abroad(c):
    page(c, FULL, 2.45)
    w = 4.32
    for i, (polish, english, name, formula, code, key) in enumerate(ROWS):
        x = 0.1 + (w + 0.13) * i
        m = x + w / 2
        c.rounded_rect(x, 0.1, x + w, 6.1, 0.12, fill="white", color="muted", width=0.9)
        c.rounded_rect(x, 5.4, x + w, 6.1, 0.12, fill=tint(MARK, 0.84), color=MARK, width=0.9)
        c.text((m, 5.75), STRUT + polish, color=MARK)
        c.text((m, 5.0), STRUT + english)
        if i == 1:
            c.label((m - 1.35, 3.2), r"\mathrm{Na^{+}}", pos="center", color=MARK)
            fitted(c, name, (m + 0.4, 3.2), 2.8, 2.4)
        else:
            fitted(c, name, (m, 3.2), 4.0, 2.7)
        c.label((m, 1.5), formula, pos="center")
        c.text((m, 1.0), STRUT + code, color=COUNT)
        c.text((m, 0.5), STRUT + key, color=COUNT, size="footnotesize")
