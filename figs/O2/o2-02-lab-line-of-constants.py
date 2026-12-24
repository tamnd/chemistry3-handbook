"""O2, Chapter 2, fig:add-lab-line. The line of the hydration constants with three substances, and empty boxes for the others."""

from _o2_02 import CENTRE, FULL, K, figure, math, page, say

H = 1.9


@figure("o2-02-lab-line-of-constants", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line with powers of ten from 0.001 to 10,000 for the constant. Acetone stands at 0.0020, ethanal at 1.2 and methanal at 2,000. Under the line are six empty boxes with short "
            "lines for names.")
def line(c):
    page(c, FULL, H)
    x = lambda k: 0.9 + 1.62 * (math.log10(k) + 3)
    y = 2.6
    c.arrow((0.4, y), (13.2, y), width=0.9)
    for e in range(-3, 5):
        c.segment((x(10.0**e), y - 0.14), (x(10.0**e), y + 0.14), width=0.9)
        c.text((x(10.0**e), y - 0.42), {0: "$1$", 1: "$10$"}.get(e, f"$10^{{{e}}}$"), size="footnotesize")
        for m in range(2, 10):
            if e < 4:
                c.segment((x(m * 10.0**e), y - 0.06), (x(m * 10.0**e), y + 0.06), width=0.4, color="muted")
    for n in ("acetone", "ethanal", "methanal"):
        c.circle((x(K[n]), y), 0.1, color=CENTRE, fill=CENTRE)
        c.segment((x(K[n]), y + 0.12), (x(K[n]), y + 0.65), color=CENTRE, width=0.8)
        say(c, x(K[n]), y + 0.95, n, colour=CENTRE)
        say(c, x(K[n]), y + 1.4, {"acetone": "0.0020", "ethanal": "1.2", "methanal": "2,000"}[n], colour=CENTRE)
    c.text((13.35, y + 0.42), r"$K_\mathrm{h}$", pos="left", gap=0)
    for k in range(6):
        x0 = 0.35 + 2.18 * k
        c.rounded_rect(x0, 0.35, x0 + 1.95, 1.25, 0.08, color="muted", width=0.8, fill="white")
        c.segment((x0 + 0.2, 0.6), (x0 + 1.75, 0.6), color="light", width=0.8)
