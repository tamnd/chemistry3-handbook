"""S14, Chapter 2, fig:giv-three-views-salt. Table salt: the shaker, one flat layer of ions, and the formula."""

from _s14_02 import STRUT, floor

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("s14-02-three-views-salt", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of table salt. What you see: a glass shaker with white salt, and small cubes on the table. What the particles do: "
            "red balls with a plus and larger blue balls with a minus take turns in rows and columns. What the symbols say: NaCl(s), one sodium ion for each chloride ion.")
def three_views_salt(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.path([(0.3, 1.1), (9.7, 1.1)], color="muted", width=1.2)
    see.polygon([(2.0, 1.1), (5.6, 1.1), (5.2, 6.6), (2.4, 6.6)], fill="#DCEAF2", color="ink", width=1.2)
    see.polygon([(2.12, 1.2), (5.48, 1.2), (5.22, 4.7), (2.38, 4.9)], fill="white", color="muted", width=0.6)
    see.path([(2.4, 6.6), (2.3, 7.5), (2.9, 8.3), (4.7, 8.3), (5.3, 7.5), (5.2, 6.6)], closed=True, fill="#9AA3AA", color="ink", width=1.2)
    for x, y in ((3.2, 7.9), (3.8, 8.0), (4.4, 7.9), (3.5, 7.5), (4.1, 7.5)):
        see.circle((x, y), 0.1, fill="ink", color="ink", width=0.3)
    for x, y, s in ((6.3, 1.12, 0.34), (6.9, 1.12, 0.42), (7.55, 1.12, 0.36), (8.2, 1.12, 0.44), (6.65, 1.56, 0.36), (7.35, 1.52, 0.4), (8.9, 1.12, 0.32)):
        see.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill="#EEF3F6", color="ink", width=0.7)
    floor(do, 1.4, 8.3, 5, 5, 1.8, r=(0.34, 0.58))
    symbols.label((5, 7.6), r"\mathrm{NaCl(s)}", pos="center", size="large")
    symbols.text((5, 5.2), STRUT + "one")
    symbols.label((5, 4.2), r"\mathrm{Na^{+}}", pos="center")
    symbols.text((5, 3.2), STRUT + "for each")
    symbols.label((5, 2.2), r"\mathrm{Cl^{-}}", pos="center")
