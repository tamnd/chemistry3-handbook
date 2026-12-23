"""A1, Chapter 5, fig:abt-five-places. 250 particles of the acid at five places of the titration."""

from _a1_05 import ANALYTE, ETHANOIC, FLASK, INK, STRUT, acid, grid_places, hydroxide, ion, page, ph_at, shares

from chb.figlib import FULL, figure

PLACES = ((0, "start"), (12.5, "half way"), (24.9, "one step before"), (25.0, "equivalence"), (25.1, "one step past"))
PH = [ph_at(v, FLASK) for v, _ in PLACES]
LEFT = [round(250 * shares(ETHANOIC, p)[0]) for p in PH]
FREE = [round(250 * 10 ** (p - 14) * (25 + v) / 2.5) for p, (v, _) in zip(PH, PLACES, strict=True)]
assert LEFT == [247, 125, 1, 0, 0] and FREE == [0, 0, 0, 0, 1], (LEFT, FREE)


@figure("a1-05-five-places-in-the-flask", size=(FULL, 2.95), aspect="auto", kind="particles",
        alt="Five boxes with 250 circles each; full circles have their proton. At 0 mL 247 are full, at 12.50 mL 125, at 24.90 mL one, at 25.00 mL none. At 25.10 mL "
            "none is full, and one dark dot is a hydroxide ion. The pH is 2.88, 4.76, 7.15, 8.73 and 10.30.")
def five(c):
    page(c, FULL, 2.95)
    w, gap = 2.5, 0.2
    for k, ((v, name), p, n, free) in enumerate(zip(PLACES, PH, LEFT, FREE, strict=True)):
        x = 0.08 + k * (w + gap)
        c.rounded_rect(x, 1.35, x + w, 5.75, 0.1, color="#9AA3AF", width=0.7)
        spots = grid_places(250, (x + 0.06, 1.42, x + w - 0.06, 5.68), seed=5 + k)
        for i, q in enumerate(spots):
            (acid if i < n else ion)(c, q, 0.068 if i >= n or n > 5 else 0.095)
        if free:
            hydroxide(c, (x + 0.5 * w, 3.55), 0.11)
        c.text((x + w / 2, 6.15), STRUT + f"{v:.2f} mL")
        c.text((x + w / 2, 6.75), STRUT + name, color="mutedtext")
        c.text((x + w / 2, 0.98), STRUT + f"pH {p:.2f}", color=ANALYTE)
    acid(c, (1.2, 0.3), 0.09)
    c.text((1.4, 0.3), STRUT + "molecule with its proton", pos="right")
    ion(c, (6.1, 0.3), 0.09)
    c.text((6.3, 0.3), STRUT + "ion", pos="right")
    hydroxide(c, (8.0, 0.3), 0.1)
    c.text((8.2, 0.3), STRUT + "hydroxide ion without a partner", pos="right", color=INK)
