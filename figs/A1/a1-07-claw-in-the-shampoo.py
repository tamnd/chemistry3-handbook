"""A1, Chapter 7, fig:edt-shampoo. EDTA on three invented labels: a food, a detergent and a tube for blood."""

from _a1_07 import EDGE, STRUT, page, ring

from chb.figlib import FULL, figure

COLOURS = "real"
STEEL = "#5B6472"
WORDS = (("salad dressing", "E385", "holds traces of metals", "that spoil the colour"), ("detergent", "EDTA", "keeps calcium away", "from the soap"), ("tube for blood", "EDTA", "takes the calcium,", "and no clot forms"))


@figure("a1-07-claw-in-the-shampoo", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three things with a label. A jar of salad dressing with E385: it holds traces of metals that spoil the colour. A bottle of detergent with EDTA: it keeps calcium away from the soap. "
            "A tube for blood with EDTA: it takes the calcium, and no clot forms.")
def labels(c):
    page(c, FULL, 2.75)
    for k, (name, code, one, two) in enumerate(WORDS):
        x = 2.35 + 4.38 * k
        if k == 0:
            c.rounded_rect(x - 1.25, 1.75, x + 1.25, 4.75, 0.3, color=STEEL, width=1.2, fill="#FBF3D9")
            c.rounded_rect(x - 1.05, 4.75, x + 1.05, 5.4, 0.1, color=STEEL, width=1.2, fill="#D9DEE5")
        elif k == 1:
            c.rounded_rect(x - 1.25, 1.75, x + 1.25, 4.5, 0.3, color=STEEL, width=1.2, fill="#D7ECF7")
            c.polygon([(x - 0.45, 4.5), (x + 0.45, 4.5), (x + 0.35, 5.4), (x - 0.35, 5.4)], fill="#2E6FA8", color=STEEL, width=1.0)
        else:
            c.rounded_rect(x - 0.95, 1.75, x + 0.95, 4.85, 0.85, color=STEEL, width=1.2, fill="#F6F8FA")
            c.polygon([(x - 1.02, 4.7), (x + 1.02, 4.7), (x + 1.02, 5.4), (x - 1.02, 5.4)], fill="#B9A3D6", color=STEEL, width=1.0)
        w = 1.05 if k < 2 else 0.8
        c.polygon([(x - w, 2.45), (x + w, 2.45), (x + w, 4.1), (x - w, 4.1)], fill="white", color=EDGE, width=0.8)
        c.text((x, 3.72), STRUT + code)
        ring(c, x, 2.98, 0.3, holds="Ca" if k != 1 else None)
        c.text((x, 6.2), STRUT + name)
        c.text((x, 1.2), STRUT + one, color="mutedtext")
        c.text((x, 0.7), STRUT + two, color="mutedtext")
