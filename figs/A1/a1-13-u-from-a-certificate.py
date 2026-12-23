"""A1, Chapter 13, fig:ubg-certificate. The line of a certificate becomes a line of the budget."""

from _a1_13 import IODINE, STRUT, W, page, sheet, tint
from chb.figlib import FULL, figure

H, U, K = 1.75, 0.0044, 2.00
assert f"{U / K:.4f}" == "0.0022"


@figure("a1-13-u-from-a-certificate", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A paper with the words SRM 136f, potassium dichromate, 99.9954 percent plus or minus 0.0044 percent, k is 2.00. An arrow with 0.0044 divided by 2.00 leads to one line of a budget: salt, 0.0022 percent.")
def certificate(c):
    page(c, FULL, H)
    sheet(c, 0.2, 0.3, 5.1, 4.15)
    for y, t in ((3.65, "SRM 136f"), (3.05, "potassium dichromate")):
        c.text((2.65, y), STRUT + t)
    c.text((2.65, 2.0), r"$99.9954\,\% \pm 0.0044\,\%$")
    c.text((2.65, 1.1), "$k = 2.00$")
    c.arrow((5.4, 2.0), (8.35, 2.0), width=1.3)
    c.text((6.85, 2.45), "$0.0044/2.00$")
    c.text((6.85, 1.55), STRUT + "divide by $k$", color="mutedtext")
    x0, x1 = 8.7, W - 0.15
    for y in (3.3, 2.55, 1.45):
        c.segment((x0, y), (x1, y), color="muted", width=0.8)
    c.polygon([(x0, 1.45), (x1, 1.45), (x1, 2.55), (x0, 2.55)], fill=tint(IODINE, 0.88), color=None, layer=0)
    c.text((x0 + 0.1, 2.92), STRUT + "source", pos="right", color="mutedtext")
    c.text((x1 - 0.1, 2.92), "$u$", pos="left")
    c.text((x0 + 0.1, 2.0), STRUT + "the salt", pos="right")
    c.text((x1 - 0.1, 2.0), r"$0.0022\,\%$", pos="left")
