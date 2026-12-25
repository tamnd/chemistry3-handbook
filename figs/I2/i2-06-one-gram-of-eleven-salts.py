"""I2, Chapter 6, fig:spn-eleven. The pull on one gram of eleven salts near room temperature."""

from _i2_06 import HUE, MAGNETS, NONMAGNETIC, page, say, tint
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

ROWS = (("Gd2(SO4)3.8H2O", r"\mathrm{Gd_2(SO_4)_3 \cdot 8H_2O}", "Gd"), ("FeSO4.7H2O", r"\mathrm{FeSO_4 \cdot 7H_2O}", "Fe"), ("(NH4)2Mn(SO4)2.6H2O", r"\mathrm{(NH_4)_2Mn(SO_4)_2 \cdot 6H_2O}", "Mn"),
        ("(NH4)Fe(SO4)2.12H2O", r"\mathrm{(NH_4)Fe(SO_4)_2 \cdot 12H_2O}", "Fe"), ("(NH4)2Co(SO4)2.6H2O", r"\mathrm{(NH_4)_2Co(SO_4)_2 \cdot 6H_2O}", "Co"), ("KCr(SO4)2.12H2O", r"\mathrm{KCr(SO_4)_2 \cdot 12H_2O}", "Cr"),
        ("K3[Fe(CN)6]", r"\mathrm{K_3[Fe(CN)_6]}", "Fe"), ("CuSO4.5H2O", r"\mathrm{CuSO_4 \cdot 5H_2O}", "Cu"))
DOWN = (("[Co(NH3)6]Cl3", r"\mathrm{[Co(NH_3)_6]Cl_3}"), ("K4[Fe(CN)6].3H2O", r"\mathrm{K_4[Fe(CN)_6] \cdot 3H_2O}"), ("ZnSO4.7H2O", r"\mathrm{ZnSO_4 \cdot 7H_2O}"))


@figure("i2-06-one-gram-of-eleven-salts", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Bars of the pull on one gram, in units of ten to the minus six. To the right: gadolinium sulfate 72.9, iron(II) sulfate 41.5, manganese(II) 37.8, iron(III) alum 30.4, cobalt(II) 24.6, chromium alum 11.5, "
            "potassium hexacyanidoferrate(III) 7.08, copper(II) sulfate 5.9. To the left of zero, hardly to be seen: hexaamminecobalt(III) chloride minus 0.38, potassium hexacyanidoferrate(II) minus 0.42, zinc sulfate minus 0.48.")
def one_gram_of_eleven_salts(c):
    page(c, FULL, 2.95)
    x = lambda v: 5.4 + v * 0.088
    top, step = 7.1, 0.56
    for v in range(0, 81, 20):
        c.segment((x(v), 1.95 if v > 30 else 0.75), (x(v), top + 0.3), color="light", width=0.7, layer=BACK)
        say(c, x(v), 0.42, str(v), hue="muted")
    for k, (name, words, m) in enumerate(ROWS):
        y, v = top - k * step, MAGNETS[name][3][-1][1]
        c.label((5.15, y), words, pos="left", gap=0)
        c.polygon([(x(0), y - 0.17), (x(v), y - 0.17), (x(v), y + 0.17), (x(0), y + 0.17)], fill=tint(HUE[m], 0.45), color=HUE[m], width=0.9)
        say(c, x(v) + 0.15, y, f"{v:g}", pos="right", hue=HUE[m])
    for k, (name, words) in enumerate(DOWN):
        y, v = top - (k + 8) * step - 0.15, NONMAGNETIC[name]
        c.label((5.15, y), words, pos="left", gap=0)
        c.polygon([(x(0), y - 0.17), (x(v), y - 0.17), (x(v), y + 0.17), (x(0), y + 0.17)], fill="ink", color="ink", width=0.9)
        say(c, x(0) + 0.15, y, f"$-${-v:g}", pos="right")
    c.segment((x(0), 0.75), (x(0), top + 0.35), width=1.2)
    say(c, 13.2, 1.55, r"pull on one gram, in $10^{-6}$ cm³/g", pos="left", hue="muted")
