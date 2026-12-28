"""T4, Chapter 12, opening. Carbonylation in three views."""

from _t4_12 import ENERGY, FULL, GREY, METAL, MARK, WATER, arrow, elements, figure, mol, page, panel, tint, words

H = 2.7


@figure("t4-12-three-views-carbonylation", size=(FULL, H), kind="three-views",
        alt="Three views of the making of acetic acid. What you see: a closed vessel with a liquid, a gas goes in from below as bubbles and a liquid leaves at the side. What the molecules do: one large metal atom holds a methyl group on one side and a carbon monoxide on the other side, next to each other. What the symbols say: methanol and carbon monoxide give acetic acid, and 135 kilojoules are set free.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.75, "What you see")
    c.path([(1.25, 1.55), (3.25, 1.55), (3.25, 4.0), (1.25, 4.0)], closed=True, color=None, width=0, fill=tint("#B7791F", 0.6))
    c.rounded_rect(1.2, 1.5, 3.3, 5.2, 0.35, color="ink", width=1.6)
    arrow(c, [(2.0, 0.95), (2.0, 1.75)])
    for x, y in ((1.9, 2.1), (2.15, 2.45), (1.75, 2.75), (2.25, 3.1), (1.95, 3.45), (2.5, 3.65), (1.6, 3.6)):
        c.circle((x, y), 0.09, color=GREY, width=0.8, fill="#ffffff")
    arrow(c, [(3.3, 2.4), (4.15, 2.4)])
    words(c, 2.25, 0.5, "A gas goes into a liquid.")

    panel(c, 4.55, 0.1, 8.95, 6.75, "What the molecules do")
    elements.atom(c, (6.75, 2.6), "Rh", r=0.55, show="symbol")
    mol(c, 5.95, 3.75, "CH3", 0.33, turn=-60)
    c.segment((6.12, 3.5), (6.42, 3.05), width=1.6)
    mol(c, 7.62, 3.95, "CO", 0.33, turn=62)
    c.segment((7.35, 3.4), (7.05, 3.05), width=1.6)
    c.path([(6.35, 4.05), (6.75, 4.25), (7.05, 3.98)], smooth=True, color="#E8710A", width=1.6, arrow="->", layer=MARK)
    words(c, 6.75, 5.1, "methyl group and CO")
    words(c, 6.75, 0.5, "They meet on one atom.")

    panel(c, 9.1, 0.1, 13.35, 6.75, "What the symbols say")
    words(c, 11.2, 4.5, r"$\mathrm{CH_3OH} + \mathrm{CO}$")
    words(c, 11.2, 3.85, r"$\longrightarrow \mathrm{CH_3COOH}$")
    words(c, 11.2, 2.6, "135 kJ are set free", colour=ENERGY)
    words(c, 11.2, 0.5, "Nothing is left over.")
