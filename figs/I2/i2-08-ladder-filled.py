"""I2, Chapter 8, fig:mlo-filled. The four fillings of the paper lab."""

from _i2_08 import COLOURS, LEVELS, flight, page, put_in
from chb.figlib import FULL, figure


@figure("i2-08-ladder-filled", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="Four ladders with electrons. Chromium(III) with six ammonia: 12 and 3, three single. Cobalt(III) with six ammonia: 12 and 6, all in t2g, none single. Cobalt(III) with six fluoride: 12 and 6, four single, with a smaller "
            "gap. Nickel(II) with six ammonia: 12 and 8, two single.")
def ladder_filled(c):
    page(c, FULL, 2.75)
    for k, (words, n, spin, single, gap) in enumerate(((r"\mathrm{[Cr(NH_3)_6]^{3+}}", 15, "high", 3, 1.0), (r"\mathrm{[Co(NH_3)_6]^{3+}}", 18, "low", 0, 1.07), (r"\mathrm{[CoF_6]^{3-}}", 18, "high", 4, 0.6),
                                                (r"\mathrm{[Ni(NH_3)_6]^{2+}}", 20, "high", 2, 0.5))):
        x, y = 1.45 + 3.35 * k, 1.35
        held = put_in(n, spin)
        for i, h in enumerate((0, 0.62, 1.24, 2.65, 2.65 + 2.2 * gap)):
            _, b = flight(c, x, y + h, LEVELS[i][1], COLOURS[i], held[i], w=0.44, gap=0.1)
            if k == 3:
                c.label((b + 0.1, y + h), rf"\mathrm{{{LEVELS[i][0]}}}", pos="right", gap=0, color=COLOURS[i], size="footnotesize")
        c.label((x, 0.78), words, pos="center", gap=0)
        c.text((x, 0.28), r"\strut " + (f"{single} single" if single else "none single"), gap=0, color="muted")
        assert sum(len(e) == 1 for f in held for e in f) == single
