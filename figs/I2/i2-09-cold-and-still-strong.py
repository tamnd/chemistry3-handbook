"""I2, Chapter 9, fig:hsb-cold. Heat and Gibbs energy of two pairs on two scales."""

from _i2_09 import HARD, HEAT, SOFT, STRUT, WARM, number, page, push, signed, tint

from chb.figlib import FULL, figure


@figure("i2-09-cold-and-still-strong", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two graphs with bars. Left the heat: aluminium with fluoride plus 4.6, a small bar upwards, mercury with iodide minus 71.5, a long bar downwards. Right the Gibbs "
            "energy: aluminium with fluoride minus 40.0, mercury with iodide minus 76.5, both downwards.")
def cold(c):
    page(c, FULL, 2.5)
    k, zero = 0.052, 4.75
    pairs = (("Al3+", "F", HARD, r"\mathrm{Al^{3+},\,F^-}"), ("Hg2+", "I", SOFT, r"\mathrm{Hg^{2+},\,I^-}"))
    for x, title, get in ((0.9, r"$\Delta H^\circ$, the heat", lambda m, h: WARM[m, h]), (7.7, r"$\Delta G^\circ$, the way it goes", lambda m, h: -push(m, h)[0])):
        c.segment((x, zero), (x + 5.0, zero), width=0.9)
        c.text((x + 2.5, 6.0), STRUT + title, gap=0)
        c.text((x - 0.12, zero), "0", pos="left", gap=0, size="footnotesize", tick=True)
        for j, (m, h, hue, word) in enumerate(pairs):
            v, a = get(m, h), x + 0.55 + 2.4 * j
            c.polygon([(a, zero), (a + 1.3, zero), (a + 1.3, zero + k * v), (a, zero + k * v)], fill=tint(hue, 0.55), color=hue, width=1.0)
            c.label((a + 0.65, zero + k * v + (0.27 if v > 0 else -0.27)), signed(v, 1), pos="center", gap=0, color=hue)
            c.label((a + 0.65, zero + (0.33 if v < 0 else -0.35)), word, pos="center", gap=0)
    assert WARM["Al3+", "F"] > 0 > WARM["Hg2+", "I"] and number(push("Al3+", "F")[0], 1) == "40.0"
    c.text((2.1, 2.2), STRUT + "the water", gap=0, color=HEAT)
    c.text((2.1, 1.78), STRUT + "gets colder", gap=0, color=HEAT)
    c.text((13.3, 0.25), STRUT + "in kJ/mol", pos="left", gap=0, color="mutedtext")
