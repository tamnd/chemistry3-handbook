"""P3, Chapter 12, fig:ext-count-independent. Substances minus elements in four vessels."""

from _p3_12 import BAD, GIBBS, page, tex, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
VESSELS = ((("C", "H2O", "CO", "CO2", "H2"), ("C", "H", "O"), 2, ""), (("CO", "H2O", "CO2", "H2"), ("C", "H", "O"), 1, ""),
           (("N2", "H2", "NH3"), ("N", "H"), 1, ""), (("N2O4", "NO2"), ("N", "O"), 0, "but 1 runs"))
for _s, _e, _n, _ in VESSELS:
    assert len(_s) - len(_e) == _n


@figure("p3-12-count-independent", size=(FULL, 2.35), kind="drawing",
        alt="Four vessels with the substances in them. Five substances from three elements: 2 reactions. Four from three: 1. Nitrogen, hydrogen "
            "and ammonia, three from two: 1. The two nitrogen oxides, two from two: 0, but one reaction runs, because nitrogen and oxygen "
            "always go together there.")
def count(c):
    page(c, FULL, 2.35)
    for k, (stuff, elements, n, note) in enumerate(VESSELS):
        x = 0.25 + 3.28 * k
        c.rounded_rect(x, 2.75, x + 3.0, 5.65, 0.3, color="ink", width=1.2, fill=tint(GIBBS, 0.93))
        spots = {5: ((0.65, 2.2), (2.2, 2.2), (1.45, 1.45), (0.65, 0.65), (2.3, 0.65)), 4: ((0.75, 2.1), (2.2, 2.1), (0.75, 0.8), (2.2, 0.8)),
                 3: ((0.75, 2.1), (2.2, 2.1), (1.5, 0.85)), 2: ((0.85, 1.45), (2.15, 1.45))}[len(stuff)]
        for s, (dx, dy) in zip(stuff, spots, strict=True):
            c.text((x + dx, 2.75 + dy), tex(s))
        words(c, (x + 1.5, 2.25), "elements: " + ", ".join(elements), color="mutedtext")
        c.text((x + 1.5, 1.45), f"${len(stuff)} - {len(elements)} = {n}$", size="large", color=BAD if note else GIBBS)
        if note:
            words(c, (x + 1.5, 0.75), note, color=BAD)
