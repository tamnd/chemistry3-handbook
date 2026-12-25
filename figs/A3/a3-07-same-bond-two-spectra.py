"""A3, Chapter 7, fig:ift-same-bond. Benzene and carbon dioxide: what each way sees."""

from _a3_07 import BEAM, BENZENE, CO2, GREEN, foothold, frame, line, page, say
from chb.figlib import FULL, figure


@figure("a3-07-same-bond-two-spectra", size=(FULL, 3.4), aspect="auto", kind="spectrum",
        alt="Two panels with sticks on an axis from 500 to 3200 per centimetre, infrared upward and Raman downward. Benzene has infrared sticks at 673, 1038, 1486, 3030 and 3080 and Raman sticks at 606, 849, 992, 1178, 1585, 1606, 3047 and 3062. "
            "Carbon dioxide has infrared sticks at 667 and 2349 and Raman sticks at 1285 and 1388. No stick stands on both sides at one place.")
def same_bond_two_spectra(c):
    page(c, FULL, 3.4)
    for y, name, of in ((6.4, "benzene", BENZENE), (2.9, "carbon dioxide", CO2)):
        g = frame(c, (500, 3300), (-1, 1), (2.2, y - 1.45, 13.1, y + 1.45))
        line(c, g, 500, 0, 3300, 0, hue="ink", width=1.1)
        for at in of["infrared"]:
            line(c, g, at, 0, at, 0.85, hue=BEAM, width=1.9)
        for at in of["raman"]:
            line(c, g, at, 0, at, -0.85, hue=GREEN, width=1.9)
        say(c, 2.0, y + 0.95, "infrared", pos="left", hue=BEAM, small=True)
        say(c, 2.0, y - 0.95, "Raman", pos="left", hue=GREEN, small=True)
        if name == "benzene":
            say(c, 2.0, y, name, pos="left", bold=True)
        else:
            c.text((2.0, y), r"$\mathrm{CO}_2$", pos="left", gap=0)
    say(c, g(667, 0)[0] + 0.2, 4.1, "667", pos="right", small=True)
    say(c, g(2349, 0)[0] + 0.2, 4.1, "2349", pos="right", small=True)
    say(c, g(1388, 0)[0] + 0.2, 1.75, "1388", pos="right", small=True)
    say(c, g(1285, 0)[0] - 0.2, 1.75, "1285", pos="left", small=True)
    h = frame(c, (500, 3300), (-1, 1), (2.2, 6.4 - 1.45, 13.1, 6.4 + 1.45))
    say(c, h(673, 0)[0] + 0.2, 7.6, "673", pos="right", small=True)
    say(c, h(992, 0)[0], 4.82, "992", small=True)
    low = frame(c, (500, 3300), (0, 1), (2.2, 1.25, 13.1, 1.3))
    foothold(c, low, (500, 1000, 1500, 2000, 2500, 3000), drop=0.32)
    say(c, 7.65, 0.35, "waves in one centimetre; all sticks have the same length", small=True, hue="muted")
