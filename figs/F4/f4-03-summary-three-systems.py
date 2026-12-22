"""F4, Chapter 3, fig:sal-summary. Three plans for a name: salts, salts with a numeral, and molecules."""

from _f4_tags import COUNT, MARK, MINUS, PLUS, page, tag, tint

from chb.figlib import FULL, figure

ROWS = (
    ("a salt", PLUS, "ions, one charge possible", r"\mathrm{MgCl_2}",
     (("magnesium", 2.05, PLUS), ("chloride", 1.6, MINUS)), "the charges that you know"),
    ("a salt with a numeral", MARK, "ions, more charges possible", r"\mathrm{FeCl_3}",
     (("iron", 0.9, PLUS), ("(III)", 0.85, MARK), ("chloride", 1.6, MINUS)), "the charge in the numeral"),
    ("a molecule", COUNT, "two non-metals, no ions", r"\mathrm{PCl_3}",
     (("phosphorus", 2.05, None), ("tri", 0.65, COUNT), ("chloride", 1.6, None)), "the counting word"),
)


@figure("f4-03-summary-three-systems", size=(FULL, 2.6), aspect="auto", kind="map",
        alt="Three rows, one for each plan. A salt such as MgCl2, magnesium chloride: the known charges give the count. A salt "
            "with a numeral such as FeCl3, iron(III) chloride: the charge in the numeral gives the count. A molecule such as "
            "PCl3, phosphorus trichloride: the counting word gives the count.")
def summary_three_systems(c):
    page(c, FULL, 2.6)
    for k, (kind, colour, made, tex, parts, who) in enumerate(ROWS):
        y = 4.55 - 2.15 * k
        c.rounded_rect(0.05, y - 0.1, 13.4, y + 1.85, 0.12, fill=tint(colour, 0.93), color=colour, width=1.0)
        c.text((0.3, y + 1.42), rf"\strut \textbf{{{kind}}}", pos="right", gap=0, color=colour)
        c.text((13.15, y + 1.42), r"\strut " + made, pos="left", gap=0, color="muted")
        c.label((0.95, y + 0.5), tex, pos="center")
        c.arrow((1.8, y + 0.5), (2.6, y + 0.5), color="muted", width=1.2)
        x = 2.9
        for words, w, tone in parts:
            x = tag(c, x, y + 0.19, words, w, tone)
        c.arrow((7.6, y + 0.5), (8.4, y + 0.5), color=colour, width=1.4)
        c.text((8.65, y + 0.5), r"\strut " + who, pos="right", gap=0)
