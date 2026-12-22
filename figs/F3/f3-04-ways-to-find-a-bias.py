"""F3, Chapter 4, fig:tru-ways-to-find-a-bias. The way from the sample to the number, and the part that each test covers."""

from _f3_04 import MEAN, READ, tint

from chb.figlib import FULL, figure

STEPS = ["sample", "treatment", "reagents", "instrument", "number"]
# A test covers the steps from the first to the last number of the pair; the second list has the holes in it.
TESTS = [("sum of two weighings", 3, 3, "only its zero"), ("known value", 1, 3, "if it goes the whole way"),
         ("blank", 1, 3, "only what is there without a sample"), ("known addition", 0, 1, "what the sample holds back"),
         ("second method", 0, 3, "all that the two do not share")]


@figure("f3-04-ways-to-find-a-bias", size=(FULL, 2.55), kind="drawing",
        alt="Four boxes in a chain, sample, treatment, reagents and instrument, lead to a number. Under them five bars "
            "show how much of the chain each test covers. The sum of two weighings covers the instrument, and only its zero. "
            "The known value and the blank cover treatment to instrument. The known addition covers sample and treatment. "
            "The second method covers all four.")
def ways_to_find_a_bias(c):
    x0, w = 3.0, 1.75
    for k, s in enumerate(STEPS[:4]):
        x = x0 + k * w
        c.polygon([(x + 0.06, 4.0), (x + w - 0.2, 4.0), (x + w - 0.2, 4.6), (x + 0.06, 4.6)], fill=tint("muted", 0.8),
                  color="muted", width=0.8)
        c.text((x + w / 2 - 0.07, 4.3), s, pos="center")
        c.arrow((x + w - 0.2, 4.3), (x + w + 0.06, 4.3), width=0.8)
    c.text((x0 + 4 * w + 0.12, 4.3), "number", pos="right", gap=0)
    for j, (name, a, b, words) in enumerate(TESTS):
        y = 3.35 - 0.78 * j
        colour = MEAN if name == "second method" else READ
        c.text((0, y + 0.2), name, pos="right", gap=0, color=colour)
        c.polygon([(x0 + a * w, y + 0.32), (x0 + (b + 1) * w - 0.14, y + 0.32), (x0 + (b + 1) * w - 0.14, y + 0.5),
                   (x0 + a * w, y + 0.5)], fill=colour, color=colour, width=0.4)
        c.text((x0 + (a + b + 1) * w / 2 - 0.07, y + 0.08), words, pos="center")
