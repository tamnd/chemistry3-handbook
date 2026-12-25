"""T1, Chapter 7, a wrong idea. Three containers with half of their content gone."""

from _t1 import arrow, page, words
from _t1_07 import B, GREY, rows_of, scattered, tank, tiny_steps
from _t1_08 import panel

from chb.figlib import FULL, figure

H = 3.0
_half = min(tiny_steps(), key=lambda r: abs(r[0] - 0.5))[1]
assert (round(_half, 2), B[0]) == (1.34, 1.03)
CASES = (("only gas", "2.0", "1.0", "half"), ("pure liquid, its vapour", "1.03", "1.03", "the same"), ("a mixture", "2.14", "1.34", "between"))


@figure("t1-07-error-half-full-is-half-strong", size=(FULL, H), kind="particles",
        alt="Three pairs of containers, full on the left and with half of the content gone on the right, all at 0 degrees Celsius. Only gas, propane: 12 molecules become 6, and the pressure goes from 2.0 to 1.0 bar, one half. A pure liquid, butane, with its vapour: the layer has half its height, and the pressure stays at 1.03 bar. A mixture of propane and butane: the layer has half its height and has lost most of its propane, and the pressure goes from 2.14 to 1.34 bar.")
def way(c):
    page(c, FULL, H)
    for k, (name, p0, p1, verdict) in enumerate(CASES):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.2, x + 4.25, 6.55, colour=GREY)
        words(c, x + 2.12, 7.0, name)
        for j, (p, left) in enumerate(((p0, 1), (p1, 0.5))):
            a = x + 0.2 + 2.15 * j
            level = 0 if k == 0 else 0.5 * left
            tank(c, a, 2.0, a + 1.65, 6.2, level, r=0.25)
            if k == 0:
                scattered(c, a + 0.05, 2.1, a + 1.6, 6.1, "P" * (12 if j == 0 else 6), 0.075, seed=2 + j, apart=0.05)
            else:
                kinds = "B" * (16 if j == 0 else 8) if k == 1 else ("P" * 5 + "B" * 11 if j == 0 else "P" + "B" * 7)
                rows_of(c, a + 0.08, 2.08, a + 1.57, 2.0 + 4.2 * level - 0.05, kinds, 2, 0.075, seed=3 + j, jitter=0.01)
                scattered(c, a + 0.05, 2.05 + 4.2 * level, a + 1.6, 6.15, "BB" if k == 1 else ("PPPB" if j == 0 else "PB"), 0.075, seed=5 + j, apart=0.1)
            words(c, a + 0.82, 1.55, f"{p} bar")
        arrow(c, [(x + 1.9, 4.3), (x + 2.3, 4.3)], colour=GREY)
        words(c, x + 2.12, 0.75, verdict)
