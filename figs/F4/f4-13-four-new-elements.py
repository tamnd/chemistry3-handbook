"""F4, Chapter 13, fig:wor-four-new. The end of the last row, with the names of 28 November 2016 and the symbols before."""

from _f4_world import COUNT, MARK, STRUT, page, temporary, tint

from chb.figlib import FULL, figure

NEW = {113: ("Nh", "nihonium"), 115: ("Mc", "moscovium"), 117: ("Ts", "tennessine"), 118: ("Og", "oganesson")}
OLD = {112: "Cn", 114: "Fl", 116: "Lv"}


@figure("f4-13-four-new-elements", size=(FULL, 1.75), aspect="auto", kind="periodic-table",
        alt="The boxes 112 to 118 at the end of the last row of the periodic table. New since 2016 are 113 Nh nihonium, 115 Mc "
            "moscovium, 117 Ts tennessine and 118 Og oganesson. Before, their symbols were Uut, Uup, Uus and Uuo.")
def four_new_elements(c):
    page(c, FULL, 1.75)
    w = 1.88
    for i, z in enumerate(range(112, 119)):
        x = 0.15 + i * w
        new = z in NEW
        c.polygon([(x, 1.55), (x + w, 1.55), (x + w, 4.0), (x, 4.0)], fill=tint(MARK, 0.85) if new else "white",
                  color="ink" if new else "muted", width=0.9)
        c.text((x + w / 2, 3.65), str(z), color="mutedtext")
        s, name = NEW[z] if new else (OLD[z], "")
        c.label((x + w / 2, 2.85), rf"\mathrm{{{s}}}", pos="center", size="Large", color="ink" if new else "muted")
        if name:
            c.text((x + w / 2, 2.05), STRUT + name)
            c.arrow((x + w / 2, 0.85), (x + w / 2, 1.45), color=COUNT, width=1.0)
            c.text((x + w / 2, 0.55), STRUT + temporary(z)[1], color=COUNT)
    c.text((0.25, 0.55), STRUT + "until 2016:", pos="right", gap=0, color=COUNT)
