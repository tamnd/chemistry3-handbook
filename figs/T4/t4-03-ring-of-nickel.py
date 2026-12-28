"""T4, Chapter 3, Section 2. Methane loses its hydrogen atoms at a surface, one after the other. Drawn as an idea."""

from _t4_03 import FULL, NICKEL, figure, page, pt, says, tint, words

H = 2.35
STEPS = (("methane comes", 4, 0, 0), ("H atoms leave carbon", 1, 3, 0), ("an O atom comes from water", 0, 4, 1), ("CO and H₂ fly off", 0, 0, 2))


@figure("t4-03-ring-of-nickel", size=(FULL, H), kind="particles",
        alt="Four pictures of a nickel surface. First a methane molecule comes near. Then three of its hydrogen atoms sit on the metal beside the carbon atom. Then the carbon atom is bare and an oxygen atom from water sits beside it. At last carbon monoxide and hydrogen molecules leave, and the surface is free again.")
def way(c):
    page(c, FULL, H)
    for k, (title, on, _, state) in enumerate(STEPS):
        x = 0.1 + 3.36 * k
        for i in range(8):
            for j in range(2):
                c.circle((x + 0.25 + 0.38 * i + 0.19 * (j % 2), 1.55 - 0.33 * j), 0.19, color=NICKEL, width=0.7, fill=tint(NICKEL, 0.45))
        lines = title.split(" from ")
        words(c, x + 1.6, 0.55, [lines[0], "from " + lines[1]] if len(lines) > 1 else lines)
        if state == 0 and on == 4:
            pt.molecule(c, (x + 1.55, 3.6), "CH4", r=0.26, turn=20)
            c.arrow((x + 1.55, 2.95), (x + 1.55, 2.3), width=1.0)
        elif state == 0:
            pt.molecule(c, (x + 1.55, 2.0), "C", r=0.26)
            pt.molecule(c, (x + 1.55, 2.38), "H", r=0.26)
            for dx in (-1.15, -0.7, 0.75):
                pt.molecule(c, (x + 1.55 + dx, 1.88), "H", r=0.26)
        elif state == 1:
            pt.molecule(c, (x + 1.3, 2.0), "C", r=0.26)
            pt.molecule(c, (x + 1.75, 2.0), "O", r=0.26)
            for dx in (-1.25, -0.85, 0.85, 1.22):
                pt.molecule(c, (x + 1.55 + dx, 1.88), "H", r=0.26)
            pt.molecule(c, (x + 2.4, 3.8), "H2", r=0.26, turn=30)
        else:
            pt.molecule(c, (x + 0.9, 3.5), "CO", r=0.26, turn=40)
            for px, py, t in ((1.9, 4.2, 20), (2.5, 3.3, 80), (1.7, 2.8, -30)):
                pt.molecule(c, (x + px, py), "H2", r=0.26, turn=t)
        if k:
            c.arrow((x - 0.32, 3.0), (x + 0.12, 3.0), width=1.2)
    says(c, 13.3, 5.5, "drawn as an idea; a real surface has more steps")
