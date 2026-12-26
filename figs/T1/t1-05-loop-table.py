"""T1, Chapter 5, Section 3. The loop and the table of its seven streams, in moles for 100 moles of fresh gas."""

from _t1 import page
from _t1_05 import S, loop

from chb.figlib import FULL, figure

H = 3.55


@figure("t1-05-loop-table", size=(FULL, H), kind="drawing",
        alt="Above the loop with its streams 1 to 7. Below the table, in mol. Nitrogen: 24.75, 112.50, 90.00, none, 90.00, 2.25, 87.75. Hydrogen: 74.25, 337.50, 270.00, none, 270.00, 6.75, 263.25. Argon: 1.00, 40.00, 40.00, none, 40.00, 1.00, 39.00. Ammonia: 45.00 in the streams 3 and 4. Sums: 100, 490, 445, 45, 400, 10, 390.")
def way(c):
    page(c, FULL, H)
    loop(c, 6.65, up=1.4, down=1.15, text={1: "fresh gas", 6: "purge"}, h=0.9)
    S.table(c, (2.0, 4.05), ["N2", "H2", "Ar", "NH3"], left=["N₂, mol", "H₂, mol", "Ar, mol", "NH₃, mol"], digits=2, sums="all, mol", height=0.6, blank="0",
            widths=[1.55] * 7)
