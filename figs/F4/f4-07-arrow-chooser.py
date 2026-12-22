"""F4, Chapter 7, fig:arr-chooser. Eight lines with a gap in place of the arrow, and the six signs that can fill it."""

from _f4_arrows import arrow, put
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure, molecules, tint

H = 3.55
LINES = [(r"\mathrm{CH_4 + 2\,O_2}", r"\mathrm{CO_2 + 2\,H_2O}", "burns until one is used up"),
         (r"\mathrm{CH_3COOH + H_2O}", r"\mathrm{CH_3COO^- + H_3O^+}", "splits, and is made again"),
         (None, None, "one ion, drawn two times"),
         (r"\mathrm{H_3N\,{:}}", r"\mathrm{H^+}", "the pair makes a bond"),
         (r"\mathrm{Cl\,{:}}", r"\mathrm{Cl}", "one electron goes to the right"),
         (r"\mathrm{CH_3COOC_2H_5}", r"\mathrm{CH_3COOH + C_2H_5OH}", "from what could I make it?"),
         (r"\mathrm{Cl}", r"\mathrm{H}", "minus end, plus end"),
         (r"\mathrm{H_3N}", r"\mathrm{Pt^{2+}}", "both electrons came from N")]
SIGNS = ("one-way", "both-ways", "resonance", "curved", "hook", "backward")


@figure("f4-07-arrow-chooser", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Eight lines with an empty box in place of the arrow. " + " ".join(
            f"{i}: {w}." for i, (_, _, w) in enumerate(LINES, 1)) + " Below stand six signs with numbers: 1 plain arrow, 2 two "
            "half arrows, 3 a line with two heads, 4 curved arrow, 5 curved arrow with half a head, 6 open double arrow.")
def arrow_chooser(c):
    page(c, FULL, H)
    ys = [8.6, 7.8, 6.7, 5.6, 4.8, 4.0, 3.2, 2.4]
    x = 4.05                                       # the middle of the gaps
    two = molecules.mechanism("mechanisms/ethanoate-two-drawings.yaml")
    for i, (y, (left, right, words)) in enumerate(zip(ys, LINES, strict=True), 1):
        c.text((0.15, y), str(i), pos="right", gap=0, color="muted")
        c.rounded_rect(x - 0.5, y - 0.26, x + 0.5, y + 0.26, 0.05, color="accent", width=0.7, fill=tint("accent", 0.93))
        if left:
            c.label((x - 0.65, y), left, pos="left", gap=0)
            c.label((x + 0.65, y), right, pos="right", gap=0)
        else:
            put(c, two, 1, x - 2.55, y, bond=0.6, arrows=False, pairs=(), letters=(1,))
            put(c, two, 2, x + 0.65, y, bond=0.6, arrows=False, pairs=(), letters=(1,))
        c.text((8.6, y), STRUT + words, pos="right", gap=0, color="muted")
    c.segment((0.1, 1.8), (2.54 * FULL - 0.1, 1.8), color="light", width=0.8)
    for k, kind in enumerate(SIGNS, 1):
        at = 0.65 + 2.2 * (k - 1)
        arrow(c, kind, (at, 1.15), 1.2, "ink", 1.0)
        c.text((at + 0.6, 0.45), str(k), pos="center", color="muted")
