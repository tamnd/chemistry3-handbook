"""S1, Chapter 8, fig:bnd-four-steps. The lab in six pictures. The grandfather is beside Mai in each one."""

from _s1 import INK, Art, box, hand, page, person, strip
from _s1_08 import bent_sponge, face, paper_ball, sheet, sock, sponge

from chb.figlib import FULL, figure

COLOURS = "real"
H, TOP, S = 1.75, 1.3, 0.44
MAI = ((-0.62, 2.75), (0.62, 2.75)), ((-0.9, 2.3), (1.0, 2.3)), ((-0.95, 2.95), (0.95, 2.95)), ((-1.75, 2.75), (1.7, 2.75)), ((-0.62, 2.75), (0.62, 2.75)), ((-1.0, 2.6), (1.0, 2.6))


@figure("s1-08-lab-moves-steps", size=(FULL, 2 * H), kind="story",
        alt="Six pictures at a table. One: Mai squashes a sponge with both hands. Two: she draws a face on her list. Three: she bends the sponge. Four: she stretches a violet sock. Five: she squashes a "
            "sheet of paper into a ball. Six: four large pieces of paper lie on the table. The grandfather stands beside her in each picture.")
def steps(c):
    page(c, FULL, 2 * H)
    who = []

    def behind(k, b):
        n = len(who)
        x, y, x1, _ = b
        gf = person(c, "grandfather", (x1 - 0.95, y + 0.1), S, left=(-0.95, 2.3), right=(0.95, 2.3), look=(-1, -0.4))
        who.append((n, x, y, gf, person(c, "mai", (x + 1.4, y + 0.1), S, left=MAI[n][0], right=MAI[n][1], look=(0, -1))))

    strip(c, 3, FULL, H, y0=2.54 * H, top=TOP, behind=behind)
    strip(c, 3, FULL, H, top=TOP, behind=behind, first=4)
    for n, x, y, _, mai in who:
        mx, my = mai.T((0, 2.75))[0]
        a = Art(c, (mx, my))
        if n == 0:
            sponge(a.sub((0, -0.42), 0.62), 0.55, 1.0)
        elif n == 1:
            b = Art(c, (x + 1.9, y + 0.62), 0.9)
            b.shape(box(-0.75, -0.35, 0.75, 0.65, 0.03), "#FFFFFF", "#8A7350", 1.1)
            for q in (-0.25, 0.25):
                b.stroke([(q, -0.35), (q, 0.65)], "#8A7350", 0.8, soft=False)
            b.stroke([(-0.75, 0.15), (0.75, 0.15)], "#8A7350", 0.8, soft=False)
            face(b.sub((-0.5, 0.4), 0.19))
            b.shape(box(-0.06, 0.0, 0.06, 0.95, 0.02).dot([[0.8, -0.55], [0.55, 0.8]]) + (0.0, -0.1), "#F2C230", INK, 0.9)
            hand(mai, "mai", (1.0, 2.3))
        elif n == 2:
            bent_sponge(a.sub((0, -0.42), 0.42), 0.6)
        elif n == 3:
            sock(a.sub((-0.78, 0.02), 0.44), 1.6)
        elif n == 4:
            paper_ball(a.sub((0, -0.3)), 0.32)
        else:
            for u, v, t in ((-0.75, 0.05, 4), (0.3, 0.12, -5), (-0.62, -0.62, -3), (0.42, -0.6, 6)):
                sheet(a.sub((u + 0.35, 0.92 * v - 0.62), turn=t), 0.82, 0.55)
        if n != 1:
            for q in MAI[n]:
                hand(mai, "mai", q)
