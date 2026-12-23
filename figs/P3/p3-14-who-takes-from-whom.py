"""P3, Chapter 14, fig:cou-who-takes-from-whom. A cut through the map at 1000 K with the gaps as arrows."""

from _p3_14 import COLOUR, FULL, GREY, figure, gibbs, name, page, words

H = 3.4
LEVELS = ("Cu2O", "PbO", "SnO2", "Fe0.947O", "ZnO")
MOVES = (("Cu2O", "Fe0.947O", "iron"), ("PbO", "SnO2", "tin"), ("Fe0.947O", "ZnO", "zinc"), ("Fe0.947O", "PbO", "lead"), ("ZnO", "Cu2O", "copper"))


@figure("p3-14-who-takes-from-whom", size=(FULL, H), kind="energy-profile",
        alt="Five levels at 1000 K: copper oxide at minus 191, lead oxide at minus 238, tin oxide at minus 367, wüstite at minus 398 and zinc oxide at minus 495 kilojoules. Three arrows go down: iron takes from copper oxide, minus 207; tin from "
            "lead oxide, minus 129; zinc from wüstite, minus 97. Two dashed arrows go up and are marked no: lead from wüstite, plus 160, and copper from zinc oxide, plus 304.")
def who(c):
    page(c, FULL, H)

    def y(g):
        return 1.0 + (g + 510) * 6.0 / 330

    for oxide in LEVELS:
        g = gibbs(oxide, 1000)
        c.segment((3.0, y(g)), (13.0, y(g)), color=COLOUR[oxide], width=1.3)
        words(c, (2.9, y(g)), f"{name(oxide)}" + f" ${g:.0f}$", pos="left", colour=COLOUR[oxide])
    for k, (a, b, metal) in enumerate(MOVES):
        x = 4.0 + 2.0 * k
        ya, yb = y(gibbs(a, 1000)), y(gibbs(b, 1000))
        good = yb < ya
        c.arrow((x, ya), (x, yb), color="ink" if good else GREY, width=2.0 if good else 1.2, dash="solid" if good else "dashed")
        words(c, (x, 8.05), metal)
        words(c, (x, 7.63), "takes it" if good else "cannot", size="footnotesize", colour="ink" if good else "mutedtext")
        gap = gibbs(b, 1000) - gibbs(a, 1000)
        c.text((x + 0.08, (ya + yb) / 2 if k != 4 else y(-300)), f"${gap:+.0f}$", pos="right", color="ink" if good else "mutedtext")
    words(c, (0.1, 8.05), "kJ for 1 mol of $\\mathrm{O_2}$", pos="right", colour="mutedtext", size="footnotesize")
