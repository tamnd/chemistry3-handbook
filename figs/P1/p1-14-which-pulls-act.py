"""P1, Chapter 14, fig:sti-which-pulls-act. Three molecules of nearly equal mass, and the pulls that act between them."""

from _p1_14 import COLD, HOT, PULL, celsius

from chb.figlib import FULL, figure, tint

THREE = ((r"\mathrm{CH_3CH_2CH_3}", "propane, 44 u", celsius("propane"), 1),
         (r"\mathrm{CH_3OCH_3}", "dimethyl ether, 46 u", celsius("dimethyl ether"), 2),
         (r"\mathrm{CH_3CH_2OH}", "ethanol, 46 u", celsius("ethanol"), 3))
LAYERS = (("clouds that lean", "muted"), ("dipoles", COLD), ("hydrogen bonds", PULL))
assert [round(t, 1) for _, _, t, _ in THREE] == [-42.1, -24.8, 78.5]


@figure("p1-14-which-pulls-act", size=(FULL, 2.3), kind="drawing",
        alt="Three stacks of blocks for molecules of nearly equal mass. Propane has one block, clouds that lean, and boils at "
            "minus 42.1 degrees Celsius. Dimethyl ether has two, clouds and dipoles, and boils at minus 24.8. Ethanol has three, "
            "clouds, dipoles and hydrogen bonds, and boils at 78.5.")
def which_pulls(c):
    for k, (formula, name, t, n) in enumerate(THREE):
        x = 5.0 * k
        for j, (words, colour) in enumerate(LAYERS[:n]):
            c.rounded_rect(x, 0.85 * j, x + 3.9, 0.85 * j + 0.75, 0.1, fill=tint(colour, 0.82), width=0.8)
            c.text((x + 1.95, 0.85 * j + 0.375), words, pos="center", halo=False)
        c.text((x + 1.95, 0.85 * n + 0.3), f"boils at {t:.1f} °C".replace("-", "\N{MINUS SIGN}"), pos="center", color=HOT)
        c.label((x + 1.95, -0.5), formula, pos="center")
        c.text((x + 1.95, -1.1), name, pos="center")
    c.view(-0.3, 14.2, -1.4, 3.2)
