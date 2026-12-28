"""T4, Chapter 13: two carbon atoms on their way through a plant"""

from _t4_13 import arrow, EQUATION, figure, FIRE, flame, FULL, MARK, page, pt, rect, says, tint, words

H = 2.85


@figure("t4-13-where-the-atom-came-from", size=(FULL, H), kind="particles",
        alt="A furnace with a tube through it. Methane and water go into the tube, and hydrogen and a carbon dioxide with a green ring come out. Methane and oxygen go to the flames outside the tube, and a carbon dioxide with an orange ring leaves through the chimney.")
def f(c):
    page(c, FULL, H)
    rect(c, 3.9, 0.9, 8.3, 5.3, colour="ink", width=1.5, fill=tint(FIRE, 0.9))
    c.path([(6.9, 5.3), (6.9, 6.7), (7.9, 6.7), (7.9, 5.3)], color="ink", width=1.5)
    rect(c, 3.1, 3.55, 9.2, 4.65, colour=EQUATION, width=1.5, fill="#ffffff")
    words(c, 6.1, 5.0, "furnace")
    flame(c, 5.2, 1.25, 0.8)
    flame(c, 6.9, 1.25, 0.8)

    def ring(x, y, ink):
        c.circle((x, y), 0.36, color=ink, width=2.0, layer=MARK)

    pt.molecule(c, (1.0, 4.35), "CH4", r=0.22)
    ring(1.0, 4.35, EQUATION)
    pt.molecule(c, (2.1, 3.85), "H2O", r=0.22, turn=30)
    arrow(c, [(2.5, 4.1), (3.75, 4.1)], colour=EQUATION, width=1.6)
    words(c, 6.1, 4.1, "over a catalyst")
    arrow(c, [(8.7, 4.1), (9.95, 4.1)], colour=EQUATION, width=1.6)
    pt.molecule(c, (10.65, 4.1), "CO2", r=0.22)
    ring(10.65, 4.1, EQUATION)
    for x, y in ((11.75, 4.4), (12.4, 3.9), (12.9, 4.5)):
        pt.molecule(c, (x, y), "H2", r=0.22, turn=40)
    words(c, 11.4, 5.0, "equation", colour=EQUATION)
    pt.molecule(c, (1.0, 1.75), "CH4", r=0.22)
    ring(1.0, 1.75, FIRE)
    pt.molecule(c, (2.1, 1.55), "O2", r=0.22, turn=20)
    arrow(c, [(2.6, 1.65), (3.75, 1.65)], colour=FIRE, width=1.6)
    arrow(c, [(7.4, 5.5), (7.4, 7.0)], colour=FIRE, width=1.6)
    pt.molecule(c, (8.65, 6.65), "CO2", r=0.22, turn=15)
    ring(8.65, 6.65, FIRE)
    words(c, 9.4, 6.65, "fire", pos="right", colour=FIRE)
    words(c, 1.5, 5.15, "raw material", colour=EQUATION)
    words(c, 1.4, 0.9, "fuel", colour=FIRE)
    says(c, 13.3, 0.35, "drawn as an idea")
