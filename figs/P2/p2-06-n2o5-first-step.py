"""P2, Chapter 6, fig:fas-n2o5-first-step. One bond between oxygen and nitrogen breaks, and each part keeps one electron."""

from _p2_06 import MARK

from chb.figlib import FULL, figure, molecules

WHOLE = molecules.structure("structures/dinitrogen-pentoxide.yaml")
PARTS = [molecules.structure(f"structures/nitrogen-{name}.yaml") for name in ("dioxide", "trioxide")]


@figure("p2-06-n2o5-first-step", size=(FULL, 1.9), kind="structure",
        alt="The Lewis structure of N2O5: two groups NO2 joined by one oxygen atom. A mark cuts the bond between the "
            "left nitrogen and that oxygen. After the arrow stand NO2 with one unpaired electron on nitrogen, and NO3 "
            "with one unpaired electron on oxygen.")
def n2o5_first_step(c):
    whole, no2, no3 = molecules.row(c, [WHOLE, "->", PARTS[0], "+", PARTS[1]], draw=molecules.lewis, gap=0.45)
    p, q = whole.at[0], whole.at[3]                    # the left nitrogen and the oxygen between the two
    m, along = (p + q) / 2, (q - p) / 2
    across = (-along[1], along[0])
    c.path([(m[0] - 0.75 * across[0], m[1] - 0.75 * across[1]), (m[0] + 0.95 * across[0], m[1] + 0.95 * across[1])],
           color=MARK, width=1.6, dash="dashed")
    c.text((m[0] + 1.1 * across[0], m[1] + 1.1 * across[1]), "this bond breaks", pos="above", color=MARK, gap=2)
    low = min(d.box[1] for d in (whole, no2, no3)) - 0.35
    for d, name in ((whole, r"\mathrm{N_2O_5}"), (no2, r"\mathrm{NO_2}"), (no3, r"\mathrm{NO_3}")):
        c.label(((d.box[0] + d.box[2]) / 2, low), name, pos="center")
