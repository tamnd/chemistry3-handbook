"""F3, Chapter 11, fig:man-examples-on-the-trumpet. Four amounts with the scatter that the rule of Horwitz expects."""

from _f3_11 import BOTH, horwitz, tint

from chb.figlib import FULL, figure

ROWS = (("salt in butter", "20 g in 1 kg", 2e-2), ("vitamin C in juice", "400 mg in 1 kg", 4e-4), ("lead in a spice", "1 mg in 1 kg", 1e-6),
        ("a mould poison in nuts", "10 µg in 1 kg", 1e-8))


@figure("f3-11-examples-on-the-trumpet", size=(FULL, 1.9), kind="graph",
        alt="Four rows with a bar around the same middle line. Salt in butter, 4 percent to each side. Vitamin C in juice, 6 percent. Lead in a "
            "spice, 16 percent. A mould poison in nuts, 32 percent.")
def examples(c):
    def x(v):
        return 4.9 + 1.75 * v / 40
    assert [round(horwitz(f)) for *_, f in ROWS] == [4, 6, 16, 32]
    c.segment((x(0), -0.2), (x(0), 1.75), color="muted", width=0.7, dash="dashed")
    for k, (words, amount, f) in enumerate(ROWS):
        y = 1.5 - 0.44 * k
        s = horwitz(f)
        c.polygon([(x(-s), y - 0.09), (x(s), y - 0.09), (x(s), y + 0.09), (x(-s), y + 0.09)], fill=tint(BOTH, 0.45), color=BOTH, width=0.6)
        c.text((0, y), words, pos="right", gap=0)
        c.text((1.72, y), amount, pos="right", gap=0, size="footnotesize", color="muted")
        c.label((x(s), y), rf"{s:.0f}\,\%", pos="right", gap=4, size="footnotesize", color=BOTH)
    c.segment((x(-42), -0.2), (x(42), -0.2), width=0.6)
    for t in (-40, -20, 0, 20, 40):
        c.tick((x(t), -0.2))
        c.label((x(t), -0.2), (f"+{t}" if t > 0 else str(t)) + r"\,\%", pos="below", size="footnotesize", tick=True, gap=3)
