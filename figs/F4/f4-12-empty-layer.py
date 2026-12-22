"""F4, Chapter 12, fig:smi-empty. The keys of alanine without a hand, of L-alanine and of D-alanine, one under the other."""

from _f4_12 import MARK, MINUS, flat, molecules, mono, page, skeleton, tint

from chb.figlib import FULL, figure

LEFT = molecules.structure("structures/alanine-l.yaml")
RIGHT = molecules.structure("structures/alanine-d.yaml")
ROWS = (("no hand given", "UHFFFAOYSA"), ("L-alanine", "REOHCLBHSA"), ("D-alanine", "UWTATZPHSA"))


@figure("f4-12-empty-layer", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Three rows. Alanine drawn without a wedge has the key QNAYBMKLOCPYGJ-UHFFFAOYSA-N. L-alanine has QNAYBMKLOCPYGJ-REOHCLBHSA-N and D-alanine "
            "QNAYBMKLOCPYGJ-UWTATZPHSA-N. The first 14 letters are equal in all three, and the middle parts differ.")
def empty_layer(c):
    page(c, FULL, 2.45)
    p, x = 0.31, 4.95
    for k, (name, middle) in enumerate(ROWS):
        y = 5.15 - 2.0 * k
        if k == 0:
            skeleton(c, flat(LEFT), (1.4, y), 0.55)
        elif k == 1:
            skeleton(c, LEFT, (1.4, y), 0.55)
        else:
            skeleton(c, RIGHT, (1.4, y), 0.55)
        c.label((2.75, y), rf"\strut {name}", pos="right", math=False, gap=0, color="mutedtext")
        key = f"QNAYBMKLOCPYGJ-{middle}-N"
        for a, b, col in ((0, 14, MARK), (15, 25, MINUS if k else None)):
            c.rounded_rect(x + a * p, y - 0.32, x + b * p, y + 0.32, 0.06, fill=tint(col, 0.86) if col else "white", color=col or "muted", width=1.0)
        for i, ch in enumerate(key):
            c.text((x + (i + 0.5) * p, y), r"\smash{" + mono(ch) + r"}\vphantom{X}", box=(p, 0.4))
        if k:
            c.segment((0.2, y + 1.0), (13.26, y + 1.0), color="light", width=0.8)
