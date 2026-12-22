"""F4, Chapter 6, fig:dep-four-sugars. Four sugars with the formula C6H12O6 that differ in their rungs."""

from _f4_06 import cross, ladder, page

from chb.figlib import FULL, figure

CHAIN = (2, 3, 5, 7, 9, 11)


@figure("f4-06-four-sugars", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Four crosses with four rungs, all C6H12O6. D-glucose: right, left, right, right. D-mannose differs at rung 2. "
            "D-galactose differs at rung 4. L-glucose differs at every rung.")
def four_sugars(c):
    page(c, FULL, 2.5, low=0.0)
    first = ladder("structures/glucose-open.yaml", CHAIN)
    turned = ["left" if w == "right" else "right" for w in first]
    for k, (name, way) in enumerate((("D-glucose", first), ("D-mannose", ladder("structures/mannose-open.yaml", CHAIN)),
                                     ("D-galactose", ladder("structures/galactose-open.yaml", CHAIN)), ("L-glucose", turned))):
        x = 1.75 + 3.33 * k
        other = [i for i, (a, b) in enumerate(zip(first, way)) if a != b]
        cross(c, (x, 4.9), [("H", "OH") if w == "right" else ("OH", "H") for w in way], "CHO", "CH2OH", arm=0.72, step=0.85,
              stress=other)
        c.text((x, 0.4), name)
    assert ladder("structures/mannose-open.yaml", CHAIN) == ["left", "left", "right", "right"]
    assert ladder("structures/galactose-open.yaml", CHAIN) == ["right", "left", "left", "right"]
