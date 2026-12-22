"""F4, Chapter 7, fig:arr-problem-lines. Six lines with the arrow covered, for the problem arr-six-lines."""

from _f4_arrows import put
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure, molecules, tint
from chb.figlib import chem as ch

H = 2.75
LINES = [(r"\mathrm{H_2O(s)}", r"\mathrm{H_2O(l)}", "ice on a warm plate"),
         (r"\mathrm{H_2O} + \mathrm{H_2O}", r"\mathrm{H_3O^+} + \mathrm{OH^-}", "in each glass of water, all the time"),
         (None, None, "ozone, drawn two times"),
         (r"\mathrm{C_2H_5OH}", r"\mathrm{C_6H_{12}O_6}", "wanted: ethanol; what could I start from?"),
         (r"\mathrm{HO\,{:}}", r"\mathrm{OH}", "light; one electron goes to the right"),
         (r"\mathrm{H}", r"\mathrm{Br}", "a book that draws a cross at the plus end")]
ch.conserved({"H2O": 2}, {"H3O+": 1, "OH-": 1})


@figure("f4-07-problem-name-the-arrow", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six lines with a gray box in place of the arrow. 1: solid water and liquid water, ice on a warm plate. 2: two molecules of water, and "
            "H3O+ and OH-, in each glass all the time. 3: two drawings of ozone. 4: ethanol and glucose, what could I start from. 5: two OH "
            "groups with a pair between them, one electron goes to the right. 6: H and Br, in a book that draws a cross.")
def problem_name_the_arrow(c):
    page(c, FULL, H)
    ys, x = [6.5, 5.6, 4.4, 3.2, 2.2, 1.2], 3.6
    two = molecules.mechanism("mechanisms/ozone-two-drawings.yaml")
    for i, (y, (left, right, words)) in enumerate(zip(ys, LINES, strict=True), 1):
        c.text((0.15, y), str(i), pos="right", gap=0, color="muted")
        c.rounded_rect(x - 0.55, y - 0.28, x + 0.55, y + 0.28, 0.05, color="muted", width=0.7, fill=tint("ink", 0.85))
        c.label((x, y), "?", pos="center")
        if left:
            c.label((x - 0.75, y), left, pos="left", gap=0)
            c.label((x + 0.75, y), right, pos="right", gap=0)
        else:
            put(c, two, 1, x - 2.45, y, bond=0.62, arrows=False)
            put(c, two, 2, x + 0.8, y, bond=0.62, arrows=False)
        c.text((6.8, y), STRUT + words, pos="right", gap=0, color="muted")
