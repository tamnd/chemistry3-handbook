"""I2, Chapter 4, fig:cfs-units. Six gaps on one ruler with three scales."""

from _i2_04 import formula, light, page
from _i2_numbers import GAP, KJ, nanometres

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("[Ni(H2O)6]2+", r"[Ni(H_2O)_6]^{2+}", 0), ("[Fe(H2O)6]2+", r"[Fe(H_2O)_6]^{2+}", 1), ("[Cr(H2O)6]3+", r"[Cr(H_2O)_6]^{3+}", 0),
        ("[Ti(H2O)6]3+", r"[Ti(H_2O)_6]^{3+}", 1), ("[Co(NH3)6]3+", r"[Co(NH_3)_6]^{3+}", 0), ("[Cr(CN)6]3-", r"[Cr(CN)_6]^{3-}", 1))


@figure("i2-04-gap-in-three-units", size=(FULL, 2.45), aspect="auto", kind="spectrum",
        alt="One ruler with three scales: 8,000 to 28,000 per centimetre, the same places as 1,250 to 357 nanometres, and as 96 to 335 kilojoules per mole. "
            "A coloured strip shows the visible light between 700 and 400 nanometres. Six complexes stand on it: nickel with water at 8,500, iron(II) with "
            "water at 10,400, chromium with water at 17,400, titanium with water at 20,300, cobalt with ammonia at 22,900, chromium with cyanide at 26,600.")
def gap_in_three_units(c):
    page(c, FULL, 2.45)
    x = lambda w: 1.35 + 10.3 * (w - 8000) / 20000        # noqa: E731
    top = 3.55
    n = 90
    a, b = nanometres(700), nanometres(400)
    for k in range(n):
        u, v = a + (b - a) * k / n, a + (b - a) * (k + 1) / n
        c.polygon([(x(u), top - 0.38), (x(v) + 0.01, top - 0.38), (x(v) + 0.01, top), (x(u), top)], fill=light(nanometres((u + v) / 2)), color=None, width=0)
    c.text((x(12500), top - 0.19), r"\strut infrared", gap=0, color="muted")
    c.text((x(b) + 0.1, top - 0.19), r"\strut ultraviolet", pos="right", gap=0, color="muted")
    for key, words, high in ROWS:
        p = x(GAP[key][0])
        y = top + 0.55 + 0.8 * high
        c.segment((p, top), (p, y), width=1.0)
        c.circle((p, top), 0.07, fill="ink", color="ink", width=0.5)
        c.label((p, y + 0.25), formula(words), pos="center", gap=0, size="footnotesize")
    for y, unit, marks in ((2.45, r"cm$^{-1}$", [(w, f"{w:,}") for w in range(8000, 28001, 4000)]),
                           (1.5, "nm", [(nanometres(v), f"{v:,}") for v in (1200, 900, 700, 600, 500, 400)]),
                           (0.55, "kJ/mol", [(v / KJ, str(v)) for v in range(100, 301, 50)])):
        c.segment((x(8000), y), (x(28000), y), width=1.0)
        for w, word in marks:
            c.segment((x(w), y), (x(w), y + 0.12), width=1.0)
            c.text((x(w), y - 0.25), word, gap=0)
        c.text((x(28000) + 0.55, y), unit, pos="right", gap=0)
