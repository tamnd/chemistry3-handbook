"""B1, Chapter 9, fig:inh-statin. A statin in the pocket of its enzyme with the shortest contacts, from the crystal 1HWK (data/B1/two-medicines). The still of
interactive/statin-in-the-seat."""

import numpy as np
from _b1 import page
from _b1_08 import say
from _b1_09 import BRAKE, COPIED, crystal, view
from chb.figlib import FULL, figure

ROWS = ((0.943, 0.244, -0.225), (0.298, -0.326, 0.897), (0.146, -0.913, -0.38))
SCALE = 0.42                                              # cm for 1 Å
CONTACTS = ((684, "OG", "O1A"), (735, "NZ", "O1B"), (690, "OD2", "O3"), (590, "NH1", "O3"), (691, "NZ", "O5"), (559, "OE2", "O5"), (755, "ND2", "O5"), (565, "OG", "O18"))


@figure("b1-09-statin-in-the-seat", size=(FULL, 3.6), kind="molecule-3d",
        alt="A molecule as thick sticks. One end, orange, is a chain with an acid group and two OH groups. The other part, grey, has three rings of six and a ring of five. Eight dashed lines lead to side chains around it, seven of them from the orange end.")
def draw(c):
    page(c, FULL, 3.6)
    all_ = view("statin-seat", ROWS, ("117", ("N1",)), ("117",))
    guest = next(a[1] for a in all_ if a[0] == "117")
    place = {(a[1], a[2]): (6.7 + SCALE * a[4], 4.5 + SCALE * a[5], SCALE * a[6]) for a in all_}
    space = {(a[1], a[2]): np.array(a[4:]) for a in all_}
    parts = []
    for n in sorted({a[1] for a in all_}):
        for orange in (False, True):
            names = [a for a in all_ if a[1] == n and (n == guest or not orange) and (n != guest or (a[2] in COPIED) == orange or not orange and a[2] == "C7")]
            if names:
                parts.append(([place[n, a[2]] for a in names], [(a[3], space[n, a[2]]) for a in names], BRAKE if orange else "#4B5563" if n == guest else "#9CA3AF", 3.8 if n == guest else 1.9))
    for n, one, two in CONTACTS:
        assert np.linalg.norm(space[n, one] - space[guest, two]) < 3.1
    crystal(c, parts, [(place[n, one], place[guest, two], "ink") for n, one, two in CONTACTS], 0.115)
    for n, words, dx, dy in ((684, "serine 684", -1.8, 0.25), (735, "lysine 735", 0, 0), (690, "aspartate 690", -2.2, -0.45), (590, "arginine 590", -1.0, -0.42), (691, "lysine 691", -1.75, -0.5), (559, "glutamate 559", 0, 0),
                             (755, "asparagine 755", 0.2, 0), (565, "serine 565", 0, -0.4)):
        p = place[n, "CB"]
        say(c, (p[0] + dx, p[1] + dy), words, "right", "mutedtext")
    p = next(place[a[1], a[2]] for a in all_ if a[3] == "F")
    c.text((p[0], p[1] + 0.3), "F")
