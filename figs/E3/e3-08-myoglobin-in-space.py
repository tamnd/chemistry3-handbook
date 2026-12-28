"""E3, Chapter 8. Myoglobin with oxygen, entry 1MBO, seen from the open side of the pocket."""

from _e3_08 import FILL, FULL, GREY, IRON, MARK, OXY, ROOT, figure, np, page, tint, words


@figure("e3-08-myoglobin-in-space", size=(FULL, 3.2), aspect="auto", kind="molecule-3d",
        alt="A chain of 153 balls, folded into a compact body. In a pocket sits a flat red ring with an iron atom in its "
             "middle and a molecule of oxygen above it. One edge of the ring looks out to the reader.")
def myoglobin_in_space(c):
    page(c, FULL, 3.2)
    from _b1_06 import atoms, haem_frame, spot
    mid, a, b, up = haem_frame("1MBO", "A")
    tip = np.radians(3)
    right = b
    ahead = np.cross(right, up)
    near, high = np.cos(tip) * ahead + np.sin(tip) * up, np.cos(tip) * up - np.sin(tip) * ahead
    balls = [p for _, n, at, p in sorted(atoms("chains", "1MBO", "A"), key=lambda q: q[1]) if at == "CA"]
    heart = np.mean(balls, axis=0)
    s = 0.175


    def put(p):
        q = p - heart
        return 8.1 + s * np.dot(q, right), 4.0 + s * np.dot(q, high), np.dot(q, near)


    seen = [put(p) for p in balls]
    ring = [put(spot("near-iron", "1MBO", "A", k, "HEM")) for k in ("CHA", "CHB", "CHC", "CHD")]
    paint = [(z, "ball", (x, y)) for x, y, z in seen]
    paint += [((p[2] + q[2]) / 2 - 0.4, "line", (p[:2], q[:2])) for p, q in zip(seen, seen[1:], strict=False)]
    depth = np.mean([q[2] for q in ring])
    front = [z for z, _, _ in paint]
    low, top = min(front), max(front)
    for z, what, q in sorted(paint, key=lambda e: e[0]):
        pale = 0.78 - 0.55 * (z - low) / (top - low)
        if what == "line":
            c.segment(*q, color=tint("#0F6868", pale), width=2.6)
        else:
            c.circle(q, 0.17, fill=tint("#0F6868", pale), color="white", width=0.5)
    # the ring is drawn last, as if the balls in front of it were glass
    c.polygon([q[:2] for q in ring], fill=tint("#C81E1E", 0.35), color="#9F1239", width=1.6, layer=MARK)
    fe = put(spot("near-iron", "1MBO", "A", "FE", "HEM"))
    guest = [put(p) for r, n, at, p in atoms("near-iron", "1MBO", "A") if r == "OXY"]
    for q in guest:
        c.circle(q[:2], 0.16, fill=tint(OXY, 0.35), color=OXY, width=0.9, layer=MARK)
    c.circle(fe[:2], 0.17, fill="#F59E0B", color=IRON, width=0.9, layer=MARK)
    c.segment((fe[0] - 0.2, fe[1] - 0.05), (3.2, 3.0), color=GREY, width=0.8, layer=MARK)
    words(c, 3.1, 3.0, "iron in the ring", pos="left", color=IRON)
    c.segment((guest[-1][0] - 0.2, guest[-1][1] + 0.05), (3.2, 4.9), color=GREY, width=0.8, layer=MARK)
    words(c, 3.1, 4.9, "oxygen", pos="left", color=OXY)
    words(c, 0.5, 1.4, "one ball for each", pos="right", color="mutedtext")
    words(c, 0.5, 0.95, "amino acid", pos="right", color="mutedtext")
