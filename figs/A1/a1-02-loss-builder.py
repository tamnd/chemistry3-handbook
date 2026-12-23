"""A1, Chapter 2, fig:sep-loss-builder. What is left after each of four steps, for three methods."""

from _a1_02 import ANALYTE, STRUT, TITRANT, W, box, lines, page, tint

from chb.figlib import FULL, figure

H = 2.35
WAYS = (("four steps of 95 \\%", (95, 95, 95, 95)), ("one bad step", (99, 70, 99, 99)), ("four good steps", (99, 99, 99, 99)))


def run(steps):
    out, x = [], 100.0
    for s in steps:
        x *= s / 100
        out.append(x)
    return out


ENDS = [run(s)[-1] for _, s in WAYS]
assert [round(e, 1) for e in ENDS] == [81.5, 67.9, 96.1]


@figure("a1-02-loss-builder", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three groups of five bars, from the start to the end. With four steps of 95 percent the bars fall evenly to 81.5 percent. With 99, 70, 99 and 99 percent they fall in the second step and "
            "end at 67.9. With four steps of 99 they end at 96.1.")
def builder(c):
    page(c, FULL, H)
    s, k, y0 = W / 3, 0.036, 1.05
    for i, (name, steps) in enumerate(WAYS):
        x0 = i * s + 0.45
        values = [100, *run(steps)]
        for j, v in enumerate(values):
            bad = j and steps[j - 1] < 90
            colour = TITRANT if bad else ANALYTE
            x = x0 + 0.72 * j
            box(c, x, y0, x + 0.54, y0 + k * v, fill=tint(colour, 0.5 if j else 0.8), color=colour, width=1.0)
            if j:
                c.text((x + 0.27, y0 - 0.02), f"\\footnotesize {steps[j - 1]}", pos="below", color=TITRANT if bad else "mutedtext")
        c.segment((x0 - 0.1, y0), (x0 + 3.55, y0), color="ink", width=0.9)
        c.segment((x0 + 0.54, y0 + 100 * k), (x0 + 3.5, y0 + 100 * k), color="muted", width=0.7, dash="dashed")
        c.text((x0 + 3.15, y0 + k * values[-1]), STRUT + f"\\textbf{{{values[-1]:.1f}}}", pos="above" if values[-1] < 95 else "below", color="ink")
        c.text((x0 + 1.7, 5.4), STRUT + name)
    c.text((W / 2, 0.15), STRUT + "below the bars: what each step lets pass, \\%", color="mutedtext")
    assert lines
