"""I2, Chapter 3, fig:cis-carbon. The three steps from the doubt to an ion without carbon."""

from _i2_03 import ELEMENT, LEFT, bow, ion, octahedron, page, panel, space

from chb.figlib import FULL, figure


@figure("i2-03-carbon-must-be-the-reason", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Three panels. In 1911 an ion with two en, and the thought that the carbon in the blades makes the hands. Then the question: can there be "
            "an ion with hands and without carbon? In 1914 an ion in the middle of three cobalt atoms, joined by six OH bridges, with no carbon.")
def carbon_must_be_the_reason(c):
    page(c, FULL, 2.6)
    xs = [2.26 + 4.47 * k for k in range(3)]
    for x, title in zip(xs, ("1911", "the doubt", "1914"), strict=True):
        panel(c, x - 2.16, 0.1, x + 2.16, 6.5, title, bold=True)
    at = octahedron(c, xs[0], 3.85, "Co", ["X", "N", "N", "Y", "N", "N"], s=1.25, r=0.3)
    for p, q in ((1, 2), (4, 5)):
        bow(c, at[p], at[q], (xs[0], 3.85), out=0.36, a=0.3, b=0.3, width=2.4, colour=LEFT)
    c.text((xs[0], 1.45), r"\strut an ion with two hands", gap=0)
    c.text((xs[0], 0.9), r"\strut its blades have carbon", gap=0, color="mutedtext")
    for k, words in enumerate(("Carbon makes hands.", "We know that from", "sugar and from acids.", "So take all carbon out", "and look again.")):
        c.text((xs[1], 4.75 - 0.6 * k), r"\strut " + words, gap=0)
    x, y = xs[2], 3.85
    atoms, sticks, _ = ion("1525674")
    keep = [k for k, (e, _, _) in enumerate(atoms) if e != "N"]
    space(c, (x, y), [(atoms[k][2], atoms[k][0] if atoms[k][0] == "Co" else "", ELEMENT[atoms[k][0]], 0.3 if atoms[k][0] == "Co" else 0.2) for k in keep],
          [(keep.index(p), keep.index(q), LEFT) for p, q in sticks if p in keep and q in keep], 0, 0, 0.0056)
    c.text((x, 1.45), r"\strut an ion with two hands", gap=0)
    c.text((x, 0.9), r"\strut it has no carbon", gap=0, color="mutedtext")
