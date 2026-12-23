"""S14, Chapter 8, fig:met-what-the-pool-cannot-say. Three open questions on cards, with the volume that answers each."""

from _s14_08 import METALLIC, STRUT, page, tint

from chb.figlib import FULL, figure

CARDS = ((("Why is copper red,", "and silver white?"), ("M2", "Solid State", "Chemistry"), "#B87333"),
         (("Why does silicon", "conduct better", "when it is warm?"), ("M2", "Solid State", "Chemistry"), "#4B5563"),
         (("Why is mercury", "a liquid?"), ("Q13", "Relativistic", "Quantum Chemistry"), "#7C8B99"))


@figure("s14-08-what-the-pool-cannot-say", size=(FULL, 1.95), kind="map",
        alt="Three cards with questions. Why is copper red and silver white, and why does silicon conduct better when it is warm: volume M2, Solid State Chemistry. Why is mercury a liquid: "
            "volume Q13, Relativistic Quantum Chemistry.")
def what_the_pool_cannot_say(c):
    page(c, FULL, 1.95)
    for k, (ask, where, colour) in enumerate(CARDS):
        x0, x1 = 0.15 + 4.45 * k, 4.4 + 4.45 * k
        m = (x0 + x1) / 2
        c.rounded_rect(x0, 2.65, x1, 4.8, 0.2, fill=tint(colour, 0.85), color=colour, width=1.0)
        for n, words in enumerate(ask):
            c.text((m, 3.725 + 0.54 * ((len(ask) - 1) / 2 - n)), STRUT + words)
        c.arrow((m, 2.6), (m, 1.95), color=METALLIC, width=2.0)
        c.text((m, 1.55), STRUT + "volume " + where[0], color=METALLIC)
        c.text((m, 1.0), STRUT + where[1])
        c.text((m, 0.5), STRUT + where[2])
