"""I2, Chapter 7, fig:hmp-result. The table to fill in for the data lab."""

from _i2_07 import gap, page, say, table
from chb.figlib import FULL, figure


@figure("i2-07-result-of-heats", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="An empty table with the rows chromium, manganese, iron, cobalt, nickel and copper and the columns gap in reciprocal centimetres, filled in, stabilization in gaps, foretold, above two lines, above one line.")
def result_of_heats(c):
    page(c, FULL, 2.75)
    xs = (0.2, 3.7, 5.9, 8.0, 10.1, 12.2)
    low = table(c, xs, 6.4, ("", "gap", "in gaps", "foretold", "two lines", "one line"), [[""] * 6] * 6, step=0.88)
    for k, (name, metal) in enumerate((("chromium", "Cr"), ("manganese", "Mn"), ("iron", "Fe"), ("cobalt", "Co"), ("nickel", "Ni"), ("copper", "Cu"))):
        y = low + 0.88 * (5.5 - k)
        say(c, 0.2, y, name, pos="right", bold=True)
        v = gap(metal)
        say(c, 3.7, y, f"{v:,}" if v >= 10000 else str(v))
        for x in xs[2:]:
            c.rounded_rect(x - 0.75, y - 0.32, x + 0.75, y + 0.32, 0.05, color="muted", width=0.8, fill="white")
    say(c, 0.2, 0.3, "gap per cm; the last three columns in kJ/mol", pos="right", small=True, hue="muted")
