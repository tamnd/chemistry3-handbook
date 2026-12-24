"""I2, Chapter 6, fig:spn-tetrahedra. The gaps of four tetrahedra beside those of high and low octahedra."""

from _i2_06 import AIMS, BETWEEN, GAP, GREY, page, say
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

ROWS = (("four neighbours", "small gap", GREY, (("[CoI4]2-", ""), ("[CoBr4]2-", r"\mathrm{CoX_4^{2-}}"), ("[CoCl4]2-", ""), ("VCl4", r"\mathrm{VCl_4}"))),
        ("six neighbours", "high spin", AIMS, (("[Mn(H2O)6]2+", ""), ("[Co(H2O)6]2+", ""), ("[Fe(H2O)6]2+", ""), ("[CoF6]3-", ""), ("[Cr(H2O)6]2+", ""), ("[Fe(H2O)6]3+", ""))),
        ("six neighbours", "low spin", BETWEEN, (("[Co(NH3)6]3+", ""), ("[Fe(CN)6]4-", ""), ("[Co(CN)6]3-", ""), ("[Fe(CN)6]3-", ""))))


@figure("i2-06-tetrahedra-stay-high", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Three rows of points on an axis of the gap from 0 to 40,000 per centimetre. Four neighbours, small gap: cobalt(II) with iodide, bromide and chloride at 2700, 2900 and 3300, vanadium tetrachloride at 9010. Six neighbours, high spin: "
            "six points from 8500 to 14,300. Six neighbours, low spin: four points from 22,900 to 35,000.")
def tetrahedra_stay_high(c):
    page(c, FULL, 2.0)
    x = lambda v: 3.4 + v * 2.4e-4
    for v in range(0, 40001, 10000):
        c.segment((x(v), 0.85), (x(v), 4.9), color="light", width=0.7, layer=BACK)
        say(c, x(v), 0.5, f"{v:,}" if v else "0")
    c.segment((x(0), 0.85), (x(40000), 0.85), width=1.2)
    say(c, x(0) - 0.4, 0.5, "gap, cm⁻¹", pos="left", small=True, hue="muted")
    for k, (one, two, hue, names) in enumerate(ROWS):
        y = 4.25 - 1.25 * k
        say(c, 0.2, y + 0.2, one, pos="right", hue=hue)
        say(c, 0.2, y - 0.22, two, pos="right", hue=hue, small=True)
        for name, words in names:
            c.circle((x(GAP[name][0]), y), 0.12, fill=hue if k < 2 else "white", color=hue, width=1.4)
            if words:
                c.label((x(GAP[name][0]), y + 0.45), words, pos="center", gap=0, size="footnotesize")
