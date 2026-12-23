"""A1, Chapter 4, fig:spc-check-forms. The rows of phosphoric acid and of carbon dioxide in water, with gaps to fill."""

from _a1_04 import GREY, PKA, STRUT, page, tint

from chb.figlib import FULL, figure

ROWS = ((3.1, "phosphoric acid", (r"$\mathrm{H_3PO_4}$", None, r"$\mathrm{HPO_4^{2-}}$", None), PKA["phosphoric acid"]),
        (1.0, "carbon dioxide", (None, r"$\mathrm{HCO_3^-}$", None), PKA["carbon dioxide in water"]))


@figure("a1-04-check-name-the-forms", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two rows of boxes with double arrows between them. First row, phosphoric acid: H3PO4, an empty box, HPO4 with two minus charges, an empty box; the "
            "constants 2.15, 7.20 and 12.35 stand over the arrows. Second row, carbon dioxide: an empty box, HCO3 minus, an empty box; the constants 6.35 and 10.33.")
def rows(c):
    page(c, FULL, 1.75)
    for y, name, forms, pk in ROWS:
        c.text((0.1, y), STRUT + name, pos="right")
        for k, f in enumerate(forms):
            x = 4.0 + 2.8 * k
            c.rounded_rect(x - 0.85, y - 0.45, x + 0.85, y + 0.45, 0.1, fill="white" if f is None else tint(GREY, 0.9), color=GREY, width=0.9,
                           **({"dash": "dashed"} if f is None else {}))
            c.text((x, y), f or "?")
            if k < len(pk):
                c.arrow((x + 0.95, y), (x + 1.85, y), color=GREY, width=1.0, both=True)
                c.text((x + 1.4, y + 0.38), f"{pk[k]:.2f}", color="mutedtext")
    c.text((0.1, 4.15), STRUT + r"over each arrow: p$K_\mathrm{a}$", pos="right", color="mutedtext")
