"""O2, Chapter 14, fig:ser-triad-turn. The triad of chymotrypsin at its true places, the still picture of interactive/triad-turn."""

from _o2_14 import ENZYME, balls, np, page, table, words

from chb.figlib import FULL, figure

H = 3.4
BONDS = [("SCA", "SCB"), ("SCB", "SOG"), ("HCA", "HCB"), ("HCB", "HCG"), ("HCG", "HND1"), ("HCG", "HCD2"), ("HND1", "HCE1"), ("HCE1", "HNE2"), ("HCD2", "HNE2"),
         ("ACA", "ACB"), ("ACB", "ACG"), ("ACG", "AOD1"), ("ACG", "AOD2")]


def places():
    """The side chains of the first molecule in units of 100 pm, turned so that the ring lies in the page and the line from serine to aspartate goes to the right."""
    rows = [r for r in table("serines-at-work", "triad") if r["chain"] in "BC" and r["residue"] in ("SER", "HIS", "ASP") and r["number"] in ("195", "57", "102")]
    p = {r["residue"][0] + r["atom"]: (r["element"], np.array([float(r[k]) for k in "xyz"])) for r in rows}
    p = {k: v for k, v in p.items() if k in {n for b in BONDS for n in b}}
    ring = np.array([p[k][1] for k in ("HCG", "HND1", "HCD2", "HCE1", "HNE2")])
    mid = ring.mean(axis=0)
    ez = np.linalg.svd(ring - mid)[2][2]
    ex = p["AOD1"][1] - p["SOG"][1]
    ex = ex - ex @ ez * ez
    ex /= np.linalg.norm(ex)
    ey = np.cross(ez, ex)
    if (p["HCB"][1] - mid) @ ey > 0:                # the ring stands on its side chain; the picture is turned and not mirrored
        ey, ez = -ey, -ez
    return {k: (e, np.array([(v - mid) @ ex, (v - mid) @ ey, (v - mid) @ ez])) for k, (e, v) in p.items()}


@figure("o2-14-triad-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Balls and sticks at the places of a crystal. Above, the front view: the oxygen atom of serine, the flat ring of histidine and one oxygen atom of aspartate stand in one line, "
            "with two dashed lines of 282 and 261 pm between them. Below, the same three from the edge of the ring, which looks like a stick now.")
def turned(c):
    page(c, FULL, H)
    p = places()
    say = {"SOG": ("SOG", "HNE2"), "HND1": ("HND1", "AOD1")}
    for x, y, s, turn, tilt, big in ((5.7, 5.2, 0.84, 0, 0, True), (5.7, 1.3, 0.84, 0, 90, False)):
        at, _ = balls(c, p, BONDS, x, y, s, turn, tilt, near=("HCG", "HND1", "HCD2", "HCE1", "HNE2"), size=0.18)
        for a, b in say.values():
            u = (at[b] - at[a]) / np.linalg.norm(at[b] - at[a])
            c.path([at[a] + 0.27 * u, at[b] - 0.27 * u], color="accent", width=1.4, dash="dashed")
            if big:
                far = round(100 * float(np.linalg.norm(p[a][1] - p[b][1])))
                assert far in (282, 261)
                words(c, *((at[a] + at[b]) / 2 + 0.5 * np.array([-u[1], u[0]]) + (0.2 if u[1] < 0 else -0.2, 0)), f"{far} pm", "accent")
        if big:
            words(c, *(at["SOG"] + (-0.35, 0)), "serine 195", ENZYME, "left")
            words(c, *(at["HCA"] + (0.35, 0)), "histidine 57", ENZYME, "right")
            words(c, *(at["ACA"] + (0.2, -0.5)), "aspartate 102", ENZYME)
    words(c, 0.2, 3.5, "from the front", "muted", "right")
    words(c, 0.2, 0.4, "the ring from its edge", "muted", "right")
