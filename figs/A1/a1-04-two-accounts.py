"""A1, Chapter 4, fig:spc-two-accounts. The account of the material and the account of the charge for a lemonade with soda."""

from _a1_04 import ANALYTE, CIT, GREY, PRODUCT, STRUT, page, tint

from chb.figlib import FULL, figure


def sheet(c, x0, x1, head, left, right, a, b, colour):
    """An account: a head, two columns with their titles, a double line and two sums."""
    c.polygon([(x0, 0.25), (x1, 0.25), (x1, 5.9), (x0, 5.9)], fill="white", color=GREY, width=0.9)
    c.polygon([(x0, 5.2), (x1, 5.2), (x1, 5.9), (x0, 5.9)], fill=tint(colour, 0.8), color=GREY, width=0.9)
    c.text(((x0 + x1) / 2, 5.55), STRUT + head)
    m = x0 + (x1 - x0) * a
    c.segment((m, 0.25), (m, 5.2), color=GREY, width=0.8)
    for x, col in (((x0 + m) / 2, left), ((m + x1) / 2, right)):
        c.text((x, 4.85), STRUT + col[0], color="mutedtext")
        for k, t in enumerate(col[1]):
            c.text((x, 4.3 - 0.52 * k), STRUT + t)
    for d in (0, 0.07):
        c.segment((x0 + 0.15, 0.95 + d), (x1 - 0.15, 0.95 + d), color=GREY, width=0.7)
    c.text(((x0 + m) / 2, 0.6), STRUT + b[0], color=colour)
    c.text(((m + x1) / 2, 0.6), STRUT + b[1], color=colour)


@figure("a1-04-two-accounts", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Two sheets of an account book. Material: what went in, 0.050 mol of citric acid; where it is, the four forms, with the sum 0.050. Charge: on the plus side "
            "sodium and oxonium ions, on the minus side the ions of citric acid, of carbonate and hydroxide. Both sides have the same sum.")
def accounts(c):
    page(c, FULL, 2.45)
    sheet(c, 0.1, 6.2, "material: citric acid", ("went in", ("0.050 mol",)), ("is there as", CIT), 0.45, ("0.050", "0.050"), ANALYTE)
    ce = [r"$\mathrm{Na^+}$", r"$\mathrm{H_3O^+}$"]
    minus = [CIT[1], r"$2\times$ " + CIT[2], r"$3\times$ " + CIT[3], r"$\mathrm{HCO_3^-}$, $2\times$ $\mathrm{CO_3^{2-}}$", r"$\mathrm{OH^-}$"]
    sheet(c, 6.7, 13.36, "charge", ("plus", ce), ("minus", minus), 0.4, ("sum of plus", "the same sum"), PRODUCT)
