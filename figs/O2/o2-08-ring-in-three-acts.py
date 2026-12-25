"""O2, Chapter 8, fig:mic-ring. Cyclohexanone and but-3-en-2-one become two rings. The still twin of interactive/ring-act-slider."""

from _o2_08 import FULL, GIVE, TAKE, fields, figure, go, nameatoms, page, piece, say, scene, step, word

H = 3.4
ACTS = [("ring-act-one-join", "first act: the join", ["H", "E"]), ("ring-act-two-close", "second act: the ring", ["H", "E"]), ("ring-act-three-water", "third act: water", ["H", "L"])]
WORDS = ["C2 goes to the far end", "C6 attacks C1", "hydroxide leaves C1", "joined: C2−C3", "closed: C6−C1", "an enone again"]


@figure("o2-08-ring-in-three-acts", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Six fields in three columns, one for each act. Six carbon atoms have the numbers 1 to 6 in all fields. First act, H and E: the enolate of cyclohexanone attacks the far end of but-3-en-2-one with C2, and a thick bond joins C2 and C3. "
            "Second act, H and E: the enolate at the end of the chain attacks C1 with C6, and a ring of six closes. Third act, H and L: hydroxide leaves from C1, and a double bond joins C1 and C6.")
def acts(c):
    page(c, FULL, H)
    b = fields(c, 2.54 * H - 0.75, 2, 3)
    for k, (name, title, letters) in enumerate(ACTS):
        way = step(name)
        x = (b[k][0] + b[k][2]) / 2
        word(c, letters, b[k][0] + 0.3, 2.54 * H - 0.38, 0.21)
        say(c, b[k][0] + 1.2, 2.54 * H - 0.38, title, "ink", "right")
        for j in (0, 1):
            f = b[k + 3 * j]
            scene(c, f, "", WORDS[k + 3 * j])
            _, at = piece(c, way, j + 1, x, (f[1] + f[3]) / 2 + 0.22, shade=[(GIVE, 1, 2), (TAKE, 3, 4), (TAKE, 4, 5), (TAKE, 5, 6)], new=[[(2, 3)], [(2, 3), (6, 1)], [(2, 3)]][k] if j else [],
                          bond=0.62 if k or j else 0.6, only=[0] if k == 2 and j else None, r=0.19)
            nameatoms(c, way, j + 1, at, range(1, 7), 0.29)
        go(c, (x, b[k][1] + 0.08), (x, b[k + 3][3] - 0.08), "ink", 1.2)
