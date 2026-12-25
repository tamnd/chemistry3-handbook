"""I2, Chapter 9, fig:hsb-answer-charge. log K1 of sixteen ions with fluoride against the charge, and the means."""

from _i2_09 import FIRST, HARD, HEAT, METAL, STRUT, ion, number, page

from chb.figlib import FULL, figure

GIVEN = {1: [-0.20, 0.40], 2: [2.05, 1.04, 1.60, 1.50, 1.40, 1.80, 1.30, 1.20, 1.57, 1.85, 4.49], 3: [7.00, 6.04, 5.20]}


@figure("i2-09-answer-charge-and-fluoride", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Dots over the charge. Charge 1: sodium minus 0.20 and silver 0.40. Charge 2: ten ions between 1.04 and 2.05, and tin far above at 4.49. Charge 3: chromium 5.20, iron "
            "6.04, aluminium 7.00. The means are 0.10, 1.53 without tin, and 6.08.")
def charge(c):
    page(c, FULL, 2.4)
    up = lambda v: 1.15 + 0.6 * v
    c.segment((2.0, 0.8), (2.0, up(7.6)), width=0.9)
    c.segment((2.0, 0.8), (12.6, 0.8), width=0.9)
    c.segment((2.0, up(0)), (12.6, up(0)), color="light", width=0.8, layer=0)
    for v in range(0, 8, 2):
        c.segment((1.92, up(v)), (2.0, up(v)), width=0.9)
        c.text((1.84, up(v)), str(v), pos="left", gap=0, size="footnotesize", tick=True)
    c.label((1.6, up(8.05)), r"\log K_1", pos="right", gap=0)
    centre = {1: 3.6, 2: 7.2, 3: 11.0}
    seen = {q: [] for q in GIVEN}
    for m, values in FIRST.items():
        if "F" not in values:
            continue
        q = int(m[-2]) if m[-2].isdigit() else 1
        seen[q].append((values["F"], m))
    for q, pairs in seen.items():
        assert sorted(v for v, _ in pairs) == sorted(GIVEN[q]), (q, pairs)
        kept = [v for v, m in pairs if m != "Sn2+"]
        mean = sum(kept) / len(kept)
        x = centre[q]
        wide = 1.75 if q == 2 else 0.8
        c.segment((x - wide if q == 2 else x + 0.25, up(mean)), (x + wide, up(mean)), color=HEAT, width=1.6)
        c.text((x + wide + 0.1, up(mean)), number(mean, 2), pos="right", gap=0, color=HEAT)
        c.label((x, 0.42), rf"{q}+" if q > 1 else "1+", pos="center", gap=0)
        many = len(kept) > 5
        for k, (v, m) in enumerate(sorted(pairs)):
            p = (x + (-1.5 + 0.333 * ((k * 3) % 10)) if many and m != "Sn2+" else x, up(v))
            c.circle(p, 0.1, n=40, fill=HARD, color=HARD)
            if not many or m == "Sn2+":
                c.label((p[0] - 0.2, p[1]), ion(m), pos="left", gap=0, color=METAL)
    c.text((7.2, up(3.0)), STRUT + "ten ions", gap=0, color="mutedtext")
    c.text((13.3, 0.42), STRUT + "charge", pos="left", gap=0, color="mutedtext")
