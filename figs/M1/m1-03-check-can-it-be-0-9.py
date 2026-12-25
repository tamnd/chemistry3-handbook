"""M1, Chapter 3, fig:avg-check-can-it-be. Three claims about a dispersity."""

from _m1_03 import FULL, FRACTIONS, GREY, INK, SOFT, bold, figure, frame, page, say

PE40 = next(f for f in FRACTIONS if f["sample"] == "PE40")
N, M = int(PE40["mn_osmometry_g_per_mol"]), int(PE40["mw_light_g_per_mol"])
assert (N, M) == (49_700, 49_400) and round(M / N, 2) == 0.99


@figure("m1-03-check-can-it-be-0-9", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three cards. Claim 1: one run on one column gave a dispersity of 0.90. Claim 2: light gave a mass average of 49,400 and osmotic pressure a number average of 49,700 grams per mole, so the dispersity is 0.99. Claim 3: one run on one column "
            "gave a dispersity of 12.")
def claims(c):
    page(c, FULL, 1.95)
    cards = [("Đ = 0.90", ["Both averages come", "from one run", "on one column."]),
             ("Đ = 0.99", [f"By light {M:,},", f"by osmosis {N:,},", "both in g/mol."]),
             ("Đ = 12", ["Both averages come", "from one run", "on one column."])]
    for k, (head, words) in enumerate(cards):
        x = 0.15 + 4.45 * k
        frame(c, x, 0.2, x + 4.25, 4.75, SOFT, "white", 1.2)
        say(c, x + 0.3, 4.25, f"claim {k + 1}", pos="right", color=GREY)
        say(c, x + 2.12, 3.2, bold(head), size="normalsize", color=INK)
        say(c, x + 2.12, 2.1, words, lead=0.48)
