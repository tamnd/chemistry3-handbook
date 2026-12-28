"""P5, Chapter 13, fig:sky-who. Which gases of the air take the heat light."""

from _p5_13 import FULL, STRUT, figure, page, says

from chb.figlib.table import Table

H = 2.15


@figure("p5-13-who-takes-part", size=(FULL, H), kind="drawing",
        alt="A table. Nitrogen and oxygen: the charge does not swing, no band, 99 of 100 molecules. Water: turns, and bends at 1595 with 62.5, share 0 to 4 percent. Carbon dioxide: 667 with 54.2 and 2349 with 665, share 426 in a million. Methane: 1306 with 33.4 and 3019 with 69.7, share 1.9 in a million. Nitrous oxide: 589 with 7.0, 1285 with 54.7, 2224 with 345, share 0.34 in a million. Ozone: 705 with 3.9, 1042 with 84.1, 1110 with 1.0, a share that changes.")
def draw(c):
    page(c, FULL, H)
    rows = [["nitrogen, oxygen", "no", "none", "none", "99 of 100"],
            ["water", "yes", "turning; 1595", "...; 62.5", "0 to 4 of 100"],
            ["carbon dioxide", "yes", "667; 2349", "54.2; 665", "426 in a million"],
            ["methane", "yes", "1306; 3019", "33.4; 69.7", "1.9 in a million"],
            ["nitrous oxide", "yes", "589; 1285; 2224", "7.0; 54.7; 345", "0.34 in a million"],
            ["ozone", "yes", "705; 1042; 1110", "3.9; 84.1; 1.0", "changes much"]]
    rows[1][3] = "many lines; 62.5"
    Table(c, [[STRUT + w for w in r] for r in rows], head=[STRUT + w for w in ("gas", "swings?", "bands, cm⁻¹", "strength, km/mol", "share of the air")],
          widths=[2.8, 1.45, 2.95, 2.9, 2.85], height=0.62, at=(0.2, 5.25), align=["left", "center", "left", "left", "left"])
    says(c, 13.2, 0.35, "measured")
