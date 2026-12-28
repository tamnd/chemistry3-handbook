"""T4, Chapter 5: three ways of ammonia with oxygen"""

from _t4_05 import arrow, BURN, chem, figure, FULL, GONE, GREY, page, RIGHT, says, water, words

H = 2.75


@figure("t4-05-three-ways-of-ammonia", size=(FULL, H), kind="energy-profile",
        alt="A ladder of enthalpy for four molecules of ammonia with oxygen. The way to nitrogen monoxide goes down by 905.5 kilojoules, the way to nitrous oxide by 1102.4 and the way to nitrogen by 1266.5. The plant wants the first, which is the highest of the three.")
def f(c):
    page(c, FULL, H)
    y0, scale = 5.6, 3.7 / 1266.5
    c.segment((0.5, y0), (4.2, y0), width=2.2)
    words(c, 2.35, y0 + 0.35, "4 ammonia and oxygen")
    for x, name, what, ink in ((5.3, "NO", chem("4NO"), RIGHT), (8.1, "N2O", chem("2N2O"), GONE), (10.9, "N2", chem("2N2"), GREY)):
        y = y0 + scale * BURN[name]
        c.segment((x - 1.0, y), (x + 1.2, y), color=ink, width=2.6)
        arrow(c, [(x + 0.1, y0), (x + 0.1, y + 0.1)], colour=ink, width=1.4)
        words(c, x + 0.3, (y + y0) / 2, f"${BURN[name]}$ kJ", pos="right", colour=ink)
        words(c, x + 0.1, y - 0.35, what, colour=ink)
    c.segment((4.2, y0), (12.2, y0), color=GREY, width=0.8, dash="dotted")
    words(c, 5.4, 6.45, "the plant wants this one", colour=RIGHT)
    words(c, 11.0, 6.45, "the lowest place", colour=GREY)
    c.arrow((0.35, 5.2), (0.35, 1.6), width=1.0)
    words(c, 0.55, 3.4, "enthalpy", pos="right")
    words(c, 0.2, 0.4, "each time 6 water come with it", pos="right", colour="mutedtext")
    says(c, 13.3, 0.4, "computed for 25 °C")
