"""F2, Chapter 3, fig:eha-ladder-of-controls. Five steps for one task, a greasy flask that has to be cleaned."""

from _f2_03 import GOOD, LIQUID, STEEL, bottle, flask, goggles, head, hood

from chb.figlib import FULL, figure, tint

STEPS = [("wear something", "goggles, gloves"), ("make a rule", "no flame here"), ("close it in", "in the hood"), ("another, or less", "10 mL, not 100"), ("leave it out", "soap and a brush")]


@figure("f2-03-ladder-of-controls", size=(FULL, 2.9), kind="drawing",
        alt="Five steps that go up from left to right. The lowest: wear something, goggles and gloves, with a head in goggles. Then: make a rule, no flame here, with a sign. "
            "Then: close it in, in the hood, with a small hood. Then: another, or less, 10 mL and not 100, with a small and a large bottle. The highest: leave it out, "
            "soap and a brush, with a flask and a brush.")
def ladder(c):
    c.view(0, 13.4, 0, 7.33)
    w, rise = 2.68, 0.78
    for i, (name, words) in enumerate(STEPS):
        x, top = w * i, 2.0 + rise * i
        shade = 0.86 - 0.13 * i
        c.polygon([(x + 0.03, 0.05), (x + w - 0.03, 0.05), (x + w - 0.03, top), (x + 0.03, top)], fill=tint(GOOD, shade), color=GOOD, width=0.9)
        c.text((x + w / 2, top - 0.38), name, gap=0)
        c.text((x + w / 2, top - 0.95), words, gap=0, size="small")
        c.text((x + w / 2, 0.42), str(5 - i), gap=0)
        m = (x + w / 2, top)
        if i == 0:
            head(c, (m[0] - 0.05, m[1] + 0.86), 0.75)
            goggles(c, (m[0] - 0.05, m[1] + 0.86), 0.75)
        elif i == 1:
            c.segment((m[0], m[1]), (m[0], m[1] + 0.6), width=1.4)
            c.rounded_rect(m[0] - 0.62, m[1] + 0.55, m[0] + 0.62, m[1] + 1.65, 0.08, fill="white", color=LIQUID, width=1.5)
            c.polygon([(m[0] + u * 0.5, m[1] + 0.68 + v * 0.8) for u, v in ((-0.25, 0.05), (-0.42, 0.4), (-0.2, 0.62), (-0.12, 0.5), (0.05, 1.0), (0.18, 0.6), (0.38, 0.42), (0.28, 0.08), (0, 0))],
                      fill=tint(LIQUID, 0.6), color=LIQUID, width=0.8)
            c.segment((m[0] - 0.55, m[1] + 0.62), (m[0] + 0.55, m[1] + 1.58), color=LIQUID, width=1.6)
        elif i == 2:
            hood(c, (m[0] - 0.65, m[1] + 0.1), 0.42, sash=1.2, duct=0.4)
            flask(c, (m[0] + 0.05, m[1] + 0.1), 0.36, 0.4)
        elif i == 3:
            bottle(c, (m[0] - 0.55, m[1]), 0.75, 1.55, STEEL)
            c.segment((m[0] - 1.05, m[1] + 0.15), (m[0] - 0.05, m[1] + 1.35), color=LIQUID, width=1.6)
            bottle(c, (m[0] + 0.55, m[1]), 0.36, 0.72, LIQUID)
        else:
            flask(c, (m[0] - 0.4, m[1]), 0.95, 1.15, "#3B78A8")
            for u, v, r in ((-0.55, 0.42, 0.09), (-0.3, 0.45, 0.12), (-0.42, 0.6, 0.07)):
                c.circle((m[0] + u, m[1] + v), r, fill="white", width=0.6)
            c.segment((m[0] + 0.6, m[1] + 0.05), (m[0] + 0.6, m[1] + 1.4), width=2.0, color=STEEL)
            for k in range(6):
                c.segment((m[0] + 0.4, m[1] + 0.12 + 0.1 * k), (m[0] + 0.8, m[1] + 0.12 + 0.1 * k), width=0.9)
