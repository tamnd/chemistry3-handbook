"""A1, Preface, fig:a1-strip. One question about a tablet, the seven verbs on the way to its answer, and the chapters that belong to each verb."""

from _a1_00 import ANALYTE, HOME, PRODUCT, STRUT, VERBS, page, strip, tint
from _a1_03 import balance, flask, paper, tablet, tube

from chb.figlib import FULL, figure

DOES = {"ask": ("500 mg", "in each?"), "sample": ("five from", "one box"), "prepare": ("ground and", "dissolved"), "separate": ("who else", "answers?"), "measure": ("drops until", "the colour"),
        "compare": ("a salt with a", "certificate"), "tell": ("a number", "and its doubt")}
assert tuple(DOES) == VERBS


@figure("a1-00-strip-of-the-volume", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="The strip of the seven verbs, all in colour. Above each verb a small drawing and what happens to a tablet. Ask: 500 mg in each? Sample: five from one box. Prepare: ground and dissolved. Separate: who else answers? "
            "Measure: drops until the colour. Compare: a salt with a certificate. Tell: a number and its doubt. Below the verbs the chapters: 1; 1; 2; 2 and 9; 5, 7, 8, 9, 10 and 12; 3, 4, 6 and 11; 13 and 14.")
def way(c):
    page(c, FULL, 2.3)
    at = strip(c, 0.1, 13.1, 1.75, lit=VERBS, h=0.72)
    foot = 4.35
    for v, (a, b) in DOES.items():
        c.text((at[v], 3.25), STRUT + a, size="footnotesize")
        c.text((at[v], 2.85), STRUT + b, size="footnotesize")
        for k, n in enumerate(HOME[v]):
            x, y = at[v] + 0.52 * (k % 3 - (min(len(HOME[v]), 3) - 1) / 2), 0.98 - 0.52 * (k // 3)
            if v == "compare":
                x, y = at[v] + 0.52 * (k % 2 - 0.5), 0.98 - 0.52 * (k // 2)
            c.circle((x, y), 0.22, fill=tint(ANALYTE, 0.88), color=ANALYTE, width=0.8)
            c.text((x, y), str(n), size="footnotesize", color=ANALYTE, gap=0)
    c.rounded_rect(at["ask"] - 0.72, foot - 0.35, at["ask"] + 0.72, foot + 1.35, 0.1, fill="#FFFEF7", color="muted", width=0.9)
    c.text((at["ask"], foot + 0.95), STRUT + r"\textbf{C}", color=PRODUCT)
    tablet(c, at["ask"], foot + 0.28, 1.0)
    for dx, dy in ((-0.42, 0), (0.42, 0), (0, 0.42), (-0.42, 0.84), (0.42, 0.84)):
        tablet(c, at["sample"] + dx, foot - 0.02 + dy, 0.72)
    flask(c, at["prepare"], foot - 0.35, 1.55)
    x = at["separate"]
    for k, (dx, dy, on) in enumerate(((-0.45, 0.9, 1), (0.1, 1.1, 0), (0.5, 0.75, 1), (-0.2, 0.45, 0), (0.35, 0.2, 0), (-0.5, 0.05, 1), (0.02, -0.12, 1))):
        c.circle((x + dx, foot + dy), 0.17, n=40 if on else 4, fill=tint(ANALYTE, 0.35) if on else "#C9CDD3", color=ANALYTE if on else "#6B7280", width=0.9)
    tube(c, at["measure"], foot - 0.35, h=1.75, w=0.34, full=0.6, marks=7)
    balance(c, at["compare"], foot - 0.35, w=1.5, show="")
    c.polygon([(at["compare"] - 0.34, foot + 0.6), (at["compare"] + 0.34, foot + 0.6), (at["compare"], foot + 1.0)], fill="#FBFAF5", color="#8B8B80", width=0.8)
    paper(c, at["tell"] - 0.62, foot - 0.35, 1.24, 1.65)
    c.text((at["tell"], foot + 0.55), r"$x \pm U$")
    for dy in (-0.02, -0.18):
        c.segment((at["tell"] - 0.42, foot + dy), (at["tell"] + 0.42, foot + dy), color="muted", width=0.7)
