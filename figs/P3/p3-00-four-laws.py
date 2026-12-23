"""P3, Preface, fig:p3-four-laws. The four laws of the volume as four small pictures."""

from _p3 import ENTROPY, GREY, HEAT, STOCK, STRUT, WORK, page, tint
from _p3_00 import W

from chb.figlib import FULL, figure

H = 2.35
D = W / 4
LAWS = [("zeroth law", ("One temperature", "for what is in balance"), "Chapter 1"),
        ("first law", ("Energy is not made", "and not lost"), "Chapter 2"),
        ("second law", ("The entropy of all", "together never falls"), "Chapter 4"),
        ("third law", ("A perfect crystal has", "no entropy at 0 K"), "Chapter 5")]


def cup(c, x, y, fill, w=0.8, h=0.75):
    c.polygon([(x - 0.37 * w, y), (x + 0.37 * w, y), (x + 0.47 * w, y + 0.75 * h), (x - 0.47 * w, y + 0.75 * h)], fill=fill, color=None)
    c.path([(x - w / 2, y + h), (x - 0.37 * w, y), (x + 0.37 * w, y), (x + w / 2, y + h)], color=STOCK, width=1.3)


@figure("p3-00-four-laws", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four panels. Zeroth law: two blocks touch one thermometer, and one temperature is there for what is in balance. First law: heat and work cross a dashed border, and energy is not made and not lost. "
            "Second law: a hot cup becomes a cold cup, and the arrow back is crossed out; the entropy of all together never falls. Third law: a curve of the entropy against the temperature starts at zero; "
            "a perfect crystal has no entropy at 0 K.")
def laws(c):
    page(c, FULL, H)
    for k, (name, lines, chapter) in enumerate(LAWS):
        x = D * (k + 0.5)
        c.rounded_rect(x - D / 2 + 0.07, 0.08, x + D / 2 - 0.07, 2.54 * H - 0.08, 0.14, fill="white", color=tint(GREY, 0.5), width=0.8)
        c.text((x, 2.02), rf"\strut\textbf{{{name}}}", gap=0)
        for i, t in enumerate(lines):
            c.text((x, 1.5 - 0.4 * i), STRUT + t, size="small", gap=0)
        c.text((x, 0.5), STRUT + chapter, size="small", color="mutedtext", gap=0)
    top = 4.0                                 # the middle of the pictures

    x = D * 0.5                               # two bodies and a third one that speaks for both
    for s, ink in ((-1, "#D9C7A6"), (1, "#C3CCD6")):
        c.rounded_rect(x + s * 0.83 - 0.55, top - 0.85, x + s * 0.83 + 0.55, top + 0.25, 0.08, fill=ink, color=STOCK, width=1.1)
    c.rounded_rect(x - 0.11, top - 0.55, x + 0.11, top + 1.35, 0.1, fill="white", color=STOCK, width=1.1)
    c.circle((x, top - 0.62), 0.2, fill=HEAT, color=STOCK, width=1.1)
    c.polygon([(x - 0.05, top - 0.6), (x + 0.05, top - 0.6), (x + 0.05, top + 0.55), (x - 0.05, top + 0.55)], fill=HEAT, color=None)
    for s, t in ((-1, "A"), (1, "B")):
        c.text((x + s * 0.9, top - 0.3), t, gap=0)

    x = D * 1.5                               # a border with two doors
    c.rounded_rect(x - 0.72, top - 0.75, x + 0.72, top + 0.75, 0.14, fill=tint(GREY, 0.93), color=STOCK, width=1.3, dash="dashed")
    c.text((x, top), r"$\Delta U$", gap=0)
    c.arrow((x - 1.45, top), (x - 0.55, top), color=HEAT, width=1.8)
    c.arrow((x + 1.45, top), (x + 0.55, top), color=WORK, width=1.8)
    c.text((x - 1.22, top + 0.32), "$q$", color=HEAT, gap=0)
    c.text((x + 1.22, top + 0.32), "$w$", color=WORK, gap=0)

    x = D * 2.5                               # coffee
    cup(c, x - 0.98, top - 0.65, "#8A5A34")
    cup(c, x + 0.98, top - 0.65, "#8A5A34")
    for dx in (-0.18, 0.05, 0.28):
        c.path([(x - 1.0 + dx + 0.06 * (-1) ** i, top + 0.3 + 0.16 * i) for i in range(6)], color=HEAT, width=1.0)
    c.arrow((x - 0.4, top + 0.15), (x + 0.4, top + 0.15), color=ENTROPY, width=1.8)
    c.arrow((x + 0.4, top - 0.4), (x - 0.4, top - 0.4), color=GREY, width=1.2, dash="dashed")
    for s in (-1, 1):
        c.segment((x - 0.16, top - 0.4 - s * 0.16), (x + 0.16, top - 0.4 + s * 0.16), color="#B3261E", width=1.8)

    x = D * 3.5                               # the entropy starts at zero
    x0, y0 = x - 1.05, top - 0.75
    c.arrow((x0, y0), (x0 + 2.25, y0), color="ink", width=0.9)
    c.arrow((x0, y0), (x0, y0 + 1.95), color="ink", width=0.9)
    c.path([(x0 + 2.0 * i / 30, y0 + 1.7 * (i / 30) ** 3 / ((i / 30) ** 3 + 0.12) * 1.12 * 0.85) for i in range(31)], color=ENTROPY, width=2.0)
    c.circle((x0, y0), 0.09, fill=ENTROPY, color=None)
    c.text((x0 - 0.22, y0 + 1.75), "$S$", color=ENTROPY, gap=0)
    c.text((x0 + 2.25, y0 - 0.28), "$T$", gap=0)
    c.text((x0, y0 - 0.28), "0", size="small", gap=0)
