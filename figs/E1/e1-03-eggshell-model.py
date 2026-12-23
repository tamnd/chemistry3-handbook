"""E1, Chapter 3, fig:tee-shell-model. A shell and enamel side by side: what they share and what not."""

from _e1 import page, tint
from _e1_03 import ENAMEL, STRUT, block

from chb.figlib import FILL, FULL, figure

ROWS = (("mineral", r"\mathrm{CaCO_3}", r"\mathrm{Ca_5(PO_4)_3OH}", False), ("in acid", "it dissolves", "it dissolves", True), ("gas in acid", "carbon dioxide", "nearly none", False),
        ("where it stands", "in a cup of vinegar", "in saliva with calcium", False), ("does mineral come back?", "no", "yes", False))


@figure("e1-03-eggshell-model", size=(FULL, 2.75), kind="drawing",
        alt="Two columns. The eggshell is calcium carbonate, makes carbon dioxide in acid, stands in vinegar and gets nothing back. Enamel is a phosphate, makes nearly no gas, "
            "stands in saliva and gets mineral back. Both dissolve in acid.")
def model(c):
    page(c, FULL, 2.75)
    c.path([(5.0, 5.35), (5.3, 6.15), (6.0, 6.5), (6.9, 6.45), (7.5, 5.95), (7.7, 5.35), (7.45, 5.4), (7.2, 5.85), (6.75, 6.15), (6.05, 6.2), (5.5, 5.95), (5.25, 5.4)],
           closed=True, color="#B45309", width=0.9, fill=tint("#B45309", 0.8), layer=FILL)
    c.text((6.35, 5.62), STRUT + "eggshell")
    block(c, 9.4, 5.35, 12.7, 6.5, "enamel", ENAMEL, 0.72)
    c.segment((0.2, 5.05), (13.2, 5.05), color="ink", width=0.8)
    for k, (what, a, b, same) in enumerate(ROWS):
        y = 4.5 - 0.95 * k
        if same:
            c.path([(4.2, y - 0.42), (13.2, y - 0.42), (13.2, y + 0.42), (4.2, y + 0.42)], closed=True, color=None, fill=tint("#0F6868", 0.82), layer=FILL)
        c.text((0.3, y), STRUT + what, pos="right", gap=0, color="mutedtext")
        for x, t in ((6.35, a), (11.05, b)):
            c.label((x, y), t, pos="center") if t.startswith("\\") else c.text((x, y), STRUT + t)
        c.segment((0.2, y - 0.475), (13.2, y - 0.475), color="light", width=0.5)
