"""F4, Chapter 11, fig:han-label. A label with all the signs, and the question that each of them answers."""

from _f4_11 import PLACE, card, centres, letter, molecules, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
NAMED = ((6, 2), (5, 3), (4, 4), (3, 5), (2, 6))    # atom of the record, number in the name


@figure("f4-11-four-signs-one-label", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A label with two lines: alpha-D-(+)-glucose, and (2S,3R,4S,5S,6R)-6-(hydroxymethyl)oxane-2,3,4,5-tetrol. Alpha leads to the question: "
            "where is the OH that the ring made? D: on which side is the lowest rung, compared with glyceraldehyde? Plus: which way does it turn "
            "light? The five letters: which way does each centre turn, by the tournament?")
def four_signs(c):
    page(c, FULL, 2.6)
    mol = molecules.structure("structures/alpha-d-glucose.yaml")
    row = [letter(mol, n) for n, _ in NAMED]
    assert row == list("SRSSR") and sorted(n for n, _ in NAMED) == centres(mol)
    card(c, 1.6, 2.55, 11.8, 4.45)
    xs = (4.55, 5.25, 6.05)
    for x, s, col in zip(xs, (r"α", "D", "(+)"), (PLACE[1], PLACE[2], PLACE[3])):
        c.text((x, 3.95), rf"\textbf{{{s}}}", size="Large", color=col)
    for x in ((xs[0] + xs[1]) / 2, 5.6):
        c.text((x, 3.95), "-", size="Large")
    c.text((6.4, 3.95), "-glucose", size="Large", pos="right", gap=0)
    letters = "(" + ",".join(rf"{k}\emph{{{s}}}" for (_, k), s in zip(NAMED, row)) + ")"
    c.text((2.0, 3.0), letters, pos="right", gap=0, color=PLACE[4])
    c.text((3.98, 3.0), "-6-(hydroxymethyl)oxane-2,3,4,5-tetrol", pos="right", gap=0)
    for x, y, tip, base, col, lines in (
            (2.3, 5.95, (4.45, 4.3), (3.0, 5.5), PLACE[1], ("Up or down: the OH", "that the ring made?")),
            (6.7, 5.95, (5.3, 4.3), (6.1, 5.5), PLACE[2], ("Like which glyceraldehyde", "is the lowest rung?")),
            (11.2, 5.95, (6.3, 4.3), (9.9, 5.5), PLACE[3], ("Which way does it", "turn light?")),
            (3.6, 1.0, (3.6, 2.72), (3.6, 1.5), PLACE[4], ("Which way does each centre", "turn, by the tournament?"))):
        c.arrow(base, tip, color=col, width=1.1)
        for k, s in enumerate(lines):
            c.text((x, y + 0.22 - 0.46 * k), rf"\strut {s}", color=col)
