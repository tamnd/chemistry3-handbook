"""A3, Chapter 12: the way of a sample from the sack to the report, and which step rules the error."""

from _a3_12 import (
    ANALYTE,
    B,
    DISTURB,
    FINE,
    FOUR,
    FULL,
    GREY,
    INK,
    RIGHT,
    WATER,
    bars,
    card,
    dot,
    figure,
    hatch,
    heap,
    machine,
    math,
    model,
    np,
    page,
    rect,
    tint,
    total,
    vial,
    words,
)


def chain(c, x0, x1, y, names):
    """Links in a row. The last one is new."""
    w = (x1 - x0) / len(names)
    for k, name in enumerate(names):
        new = k == len(names) - 1
        ink, a, b = (RIGHT, 0.75, 2.4) if new else (DISTURB, 0.88, 3.4)
        c.rounded_rect(x0 + k * w + 0.08, y - 0.55, x0 + (k + 1) * w - 0.08, y + 0.55, 0.45, color=ink, width=b, fill=tint(ink, a))
        words(c, x0 + (k + 0.5) * w, y, name)
        if k:
            c.segment((x0 + k * w - 0.2, y), (x0 + k * w + 0.2, y), color=INK, width=3.0)


@figure("a3-12-opening-half-a-percent", size=(FULL, 1.9), kind="drawing",
        alt="A chain of five links between a sack and a report. The links are called take, grind, dissolve, clean and read. The first four are dull and rusty. The last one is shiny. Under the chain: the first four together are wrong by 5 percent, and the last one by half a percent. The report says plus or minus 5 percent.")
def opening(c):
    page(c, FULL, 1.9)
    model(c, 13.3, 4.5)
    c.polygon([(0.35, 1.6), (0.25, 3.1), (0.5, 3.6), (1.35, 3.6), (1.6, 3.1), (1.5, 1.6)], fill="#D6C29B", color="#6B4F2A", width=1.1)
    c.segment((0.45, 3.4), (1.4, 3.4), color="#6B4F2A", width=1.4)
    words(c, 0.92, 2.5, "tea")
    chain(c, 1.75, 11.0, 2.5, ("take", "grind", "dissolve", "clean", "read"))
    rect(c, 11.35, 1.5, 13.2, 3.7, "white", INK, 0.9)
    words(c, 12.27, 3.3, "report", size=FINE)
    words(c, 12.27, 2.7, "24 mg/g")
    words(c, 12.27, 2.1, r"$\pm$ 5 percent", DISTURB)
    c.path([(1.85, 1.35), (1.85, 1.15), (9.05, 1.15), (9.05, 1.35)], color=GREY, width=0.9)
    words(c, 5.45, 0.75, "wrong by 5 percent, all together", DISTURB)
    c.path([(9.25, 1.35), (9.25, 1.15), (10.95, 1.15), (10.95, 1.35)], color=GREY, width=0.9)
    words(c, 10.1, 0.75, "half a percent", RIGHT)


@figure("a3-12-three-views-extraction", size=(FULL, 2.5), kind="three-views",
        alt="Three panels. What you see: a glass with two liquids, the yellow one above the blue one, and one line between them. What the particles do: full circles are crossing the line in both ways, and there are five times as many above as below. What the symbols say: D is the concentration in B divided by the concentration in water, and it is 5.")
def three(c):
    page(c, FULL, 2.5)
    for k, name in enumerate(("what you see", "what the particles do", "what the symbols say")):
        x0 = 0.15 + 4.42 * k
        card(c, x0, 0.15, x0 + 4.3, 5.5)
        words(c, x0 + 2.15, 5.9, name)
    rect(c, 1.5, 0.9, 3.1, 2.5, tint(WATER, 0.8))
    rect(c, 1.5, 2.5, 3.1, 3.9, tint(B, 0.65))
    c.segment((1.5, 2.5), (3.1, 2.5), color=INK, width=0.8)
    c.path([(1.4, 4.8), (1.5, 4.7), (1.5, 0.9), (3.1, 0.9), (3.1, 4.7), (3.2, 4.8)], color=INK, width=1.2)
    words(c, 3.25, 3.2, "liquid B", pos="right", size=FINE)
    words(c, 3.25, 1.7, "water", pos="right", size=FINE)
    rect(c, 4.75, 0.4, 8.7, 2.6, tint(WATER, 0.88))
    rect(c, 4.75, 2.6, 8.7, 4.8, tint(B, 0.8))
    c.segment((4.75, 2.6), (8.7, 2.6), color=INK, width=0.8)
    for x, y in ((5.1, 3.1), (5.7, 4.3), (6.0, 3.6), (6.45, 4.45), (6.75, 3.45), (7.2, 4.1), (7.55, 3.2), (7.9, 4.5), (8.35, 3.75), (5.2, 3.9)):
        dot(c, x, y)
    for x, y in ((5.6, 1.1), (7.75, 1.3)):
        dot(c, x, y)
    c.arrow((6.35, 1.9), (6.35, 3.1), color=ANALYTE, width=1.1)
    c.arrow((7.05, 3.1), (7.05, 1.9), color=ANALYTE, width=1.1)
    words(c, 6.72, 5.13, "X crosses in both ways", size=FINE)
    words(c, 11.14, 3.6, r"$D = \dfrac{c_\mathrm{B}}{c_\mathrm{water}} = 5$")
    words(c, 11.14, 2.0, "all forms of X", size=FINE)
    words(c, 11.14, 1.55, "are counted together", size=FINE)


@figure("a3-12-field-to-vial", size=(FULL, 2.9), kind="drawing",
        alt="Six pictures in two rows, joined by arrows. A sack of 25 kilograms. A bag of 500 grams. A mill with powder. A spoon with 2.0 grams. A flask with 100 millilitres of water. A vial, a needle with 10 microlitres, and an instrument.")
def way(c):
    page(c, FULL, 2.9)
    model(c, 13.3, 7.1)
    at = [(2.2, 5.0), (6.7, 5.0), (11.2, 5.0), (2.2, 1.35), (6.7, 1.35), (11.2, 1.35)]
    c.polygon([(1.5, 4.4), (1.4, 5.9), (1.6, 6.5), (2.8, 6.5), (3.0, 5.9), (2.9, 4.4)], fill="#D6C29B", color="#6B4F2A", width=1.1)
    c.segment((1.55, 6.28), (2.85, 6.28), color="#6B4F2A", width=1.4)
    c.polygon([(6.3, 4.4), (6.2, 5.3), (6.4, 5.6), (7.0, 5.6), (7.2, 5.3), (7.1, 4.4)], fill="#E7DABF", color="#6B4F2A", width=1.0)
    # the mill
    c.polygon([(10.5, 6.5), (11.9, 6.5), (11.4, 5.8), (11.0, 5.8)], fill="#CBD5E1", color=INK, width=1.0)
    rect(c, 10.85, 5.2, 11.55, 5.8, "#94A3B8", INK, 1.0)
    c.segment((11.55, 5.5), (12.1, 5.5), color=INK, width=1.6)
    c.segment((12.1, 5.5), (12.1, 5.85), color=INK, width=1.6)
    heap(c, 11.2, 4.4, 1.4, 0.55, "#7C9A5B", "#4D5F33")
    # the spoon
    c.segment((2.55, 1.45), (4.0, 1.75), color="#64748B", width=2.4)
    t = np.linspace(0, 2 * math.pi, 50)
    c.polygon([(2.0 + 0.65 * math.cos(a), 1.35 + 0.28 * math.sin(a)) for a in t], fill="#CBD5E1", color=INK, width=1.0)
    heap(c, 2.0, 1.32, 1.0, 0.35, "#7C9A5B", "#4D5F33")
    # the flask
    c.polygon([(5.98, 0.8), (7.42, 0.8), (7.1, 1.5), (6.3, 1.5)], fill=tint("#7C9A5B", 0.6), color=None)
    c.path([(6.5, 2.7), (6.5, 1.95), (5.95, 0.75), (7.45, 0.75), (6.9, 1.95), (6.9, 2.7)], color=INK, width=1.2)
    # vial, needle, instrument
    vial(c, 10.0, 0.75, tint(ANALYTE, 0.7))
    c.segment((10.0, 1.75), (10.0, 2.35), color=INK, width=0.8)
    rect(c, 9.9, 2.2, 10.1, 2.75, "white", INK, 0.8)
    machine(c, 11.9, 0.75, 1.7, 1.5)
    for (x, y), top, below in zip(at, ("sack", "bag", "mill", "spoon", "flask", "vial, needle, instrument"), ("25 kg", "500 g", "500 g of powder", "2.0 g", "100 mL", "10 µL"), strict=True):
        words(c, x, y - 0.95, f"{top}: {below}")
    for a, b in ((3.4, 5.8), (7.6, 10.2)):
        c.arrow((a, 5.3), (b, 5.3), color=INK, width=1.1)
    c.arrow((4.25, 1.75), (5.6, 1.75), color=INK, width=1.1)
    c.arrow((7.9, 1.75), (9.5, 1.75), color=INK, width=1.1)
    c.path([(11.2, 3.75), (11.2, 3.3), (2.2, 3.3)], color=INK, width=1.1)
    c.arrow((2.2, 3.3), (2.2, 2.4), color=INK, width=1.1)


@figure("a3-12-error-of-each-step", size=(FULL, 2.6), kind="graph",
        alt="Four squares side by side with sides of 5, 2, 0.5 and 0.2. The square of the sampling has the area 25, that of the preparation 4, that of the instrument 0.25 and that of the standard 0.04. The last two can hardly be seen.")
def squares(c):
    page(c, FULL, 2.6)
    model(c, 13.3, 6.2)
    x, y, s = 0.4, 1.2, 0.95
    for (name, e), gap in zip(FOUR, (1.5, 1.5, 1.9, 0), strict=True):
        if name == "sampling":
            hatch(c, x, y, x + s * e, y + s * e, step=0.35)
        else:
            rect(c, x, y, x + s * e, y + s * e, tint(ANALYTE, 0.5), ANALYTE, 1.0)
        words(c, x + s * e / 2, y + s * e + 0.3, f"area {e * e:g}")
        words(c, x + s * e / 2, 0.75, name)
        words(c, x + s * e / 2, 0.3, f"side {e:g}", "mutedtext", size=FINE)
        x += s * e + gap


@figure("a3-12-better-instrument-same-report", size=(FULL, 2.4), kind="graph",
        alt="Four bars for the error of the report in percent. Today 5.41. With a perfect instrument 5.39. With half the error of the preparation 5.13. With half the error of the sampling 3.25.")
def offers(c):
    page(c, FULL, 2.4)
    model(c, 13.3, 5.7)
    today = total(5, 2, 0.5, 0.2)
    p = bars(c, (1.0, 1.2, 13.2, 5.1), [("today", round(today, 2)), (["a perfect", "instrument"], round(total(5, 2, 0, 0.2), 2)), (["preparation:", "half the error"], round(total(5, 1, 0.5, 0.2), 2)),
             (["sampling:", "half the error"], round(total(2.5, 2, 0.5, 0.2), 2))], 6, ylabel="error of the report, percent", ticks=range(0, 7), form="{:.2f}", inside=True)
    p.level(today, color=GREY)


@figure("a3-12-check-which-step", size=(FULL, 2.3), kind="graph",
        alt="Three groups of three bars, in percent. Laboratory A: sampling 5, preparation 2, instrument 0.5. Laboratory B: sampling 1, preparation 4, instrument 1. Laboratory C: sampling 3, preparation 1, instrument 3.")
def which(c):
    page(c, FULL, 2.3)
    model(c, 13.3, 5.5)
    for k, (name, parts) in enumerate((("A", (5, 2, 0.5)), ("B", (1, 4, 1)), ("C", (3, 1, 3)))):
        x0 = 0.9 + 4.35 * k
        bars(c, (x0, 1.4, x0 + 3.7, 4.7), list(zip(("sampling", ["", "preparation"], "instrument"), parts, strict=True)), 5.5, ticks=range(0, 6), ylabel="percent" if k == 0 else "", fine=True)
        words(c, x0 + 1.85, 0.3, "laboratory " + name)


@figure("a3-12-summary-the-way", size=(FULL, 3.2), kind="drawing",
        alt="A table with five rows. Take: the part is not like the whole, found by repeats from the sack. Grind: warm, dusty, steel comes in, found by a clean stone in the mill. Dissolve: something stays behind, found by a known addition. Clean and hold: loss in the wash, a full column, found by a known addition and a second column. Fill and read: cap, air, last sample, found by a blank that goes the whole way.")
def summary(c):
    page(c, FULL, 3.2)
    x = (0.15, 2.75, 8.1, 13.3)
    rows = (("take", ["the part is not", "like the whole"], ["repeats that begin", "at the sack"]),
            ("grind", ["heat, dust, a little", "of the mill comes in"], ["a clean sample", "through the mill"]),
            ("dissolve", ["something stays", "behind"], ["a known amount,", "added at the start"]),
            ("hold and wash", ["lost in the wash,", "or the column is full"], ["the same, and a", "second column"]),
            ("fill and read", ["cap, air, hand,", "the last sample"], ["a blank that goes", "the whole way"]))
    for k, t in enumerate(("step", "what may go wrong", "the witness")):
        words(c, x[k] + 0.2, 7.7, r"\textbf{" + t + "}", pos="right")
    top, h = 7.35, 1.4
    for k, (a, b, w) in enumerate(rows):
        y = top - h * k
        rect(c, x[0], y - h, x[3], y, tint(GREY, 0.93) if k % 2 == 0 else "white")
        words(c, x[0] + 0.2, y - h / 2, a, ANALYTE, pos="right")
        for j in range(2):
            words(c, x[1] + 0.2, y - 0.46 - 0.5 * j, b[j], pos="right")
            words(c, x[2] + 0.2, y - 0.46 - 0.5 * j, w[j], RIGHT, pos="right")
    for k in range(6):
        c.segment((x[0], top - h * k), (x[3], top - h * k), color=GREY, width=1.0 if k in (0, 5) else 0.5)
