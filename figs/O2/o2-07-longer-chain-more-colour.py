"""O2, Chapter 7, fig:ald-colour. Three rows of double bonds and the places of their strong bands."""

from _o2_07 import CENTRE, FULL, chain, figure, general, np, page, say, tint

COLOURS = "real"
H = 3.2
X0, X1 = 6.6, 12.9
LOW, HIGH = 180.0, 460.0
ROWS = ((5.75, 188, "below 200 nm", 1.0), (3.65, 210, "about 210 nm", 1.0), (1.5, 327, "327 nm", 1.0))


def at(nm):
    return X0 + (X1 - X0) * (nm - LOW) / (HIGH - LOW)


@figure("o2-07-longer-chain-more-colour", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Three rows. Left the molecules, right their bands on one scale of wavelength from 180 to 460 nm with the visible light from 400 nm on in violet and blue. A single C=O: the band lies below 200 nm. C=C beside C=O: about 210 nm. The dienone with a benzene ring at each end: a wide band at 327 nm whose right side runs into the violet.")
def rows(c):
    page(c, FULL, H)
    c.polygon([(at(400), 1.2), (at(435), 1.2), (at(435), 7.3), (at(400), 7.3)], color=None, fill="#E3D3F5")
    c.polygon([(at(435), 1.2), (at(460), 1.2), (at(460), 7.3), (at(435), 7.3)], color=None, fill="#CFDDF9")
    say(c, at(430), 7.6, "visible light", "mutedtext")
    for y, middle, words, high in ROWS:
        nm = np.linspace(LOW, HIGH, 260)
        half = 2600.0 if middle < 300 else 3300.0
        curve = 1.35 * high * np.exp(-np.log(2) * ((1e7 / nm - 1e7 / middle) / half) ** 2)
        c.polygon([(at(LOW), y - 0.3), *[(at(a), y - 0.3 + b) for a, b in zip(nm, curve, strict=True)], (at(HIGH), y - 0.3)], color=None, fill=tint(CENTRE, 0.8))
        c.path([(at(a), y - 0.3 + b) for a, b in zip(nm, curve, strict=True)], color=CENTRE, width=1.4)
        c.segment((X0, y - 0.3), (X1, y - 0.3), color="ink", width=0.8)
        say(c, at(middle) + (0.75 if middle < 300 else 0.0), y + (0.7 if middle < 300 else 1.32), words, CENTRE, "right" if middle < 300 else "center")
    for nm in (200, 250, 300, 350, 400, 450):
        c.segment((at(nm), 1.2), (at(nm), 1.1), color="ink", width=0.8)
        say(c, at(nm), 0.8, str(nm))
    say(c, at(320), 0.3, "wavelength in nm")
    chain(c, "C C(=O)", 3.1, 5.95, 0.75, shade=False)
    chain(c, "C = C C(=O) C", 3.1, 3.9, 0.75, shade=False)
    s = 0.866
    xy = {1: (0, 0), 2: (0, 1), 3: (-s, -0.5), 4: (-2 * s, 0), 5: (s, -0.5), 6: (2 * s, 0)}
    for first, middle, turn in ((11, (-3 * s, -0.5), 30), (21, (3 * s, -0.5), 150)):
        corner = np.array(middle)
        # the ring hangs on its first atom, and its middle lies in the line of the bond that comes in
        way = np.array([-s, -0.5]) if first == 11 else np.array([s, -0.5])
        for k in range(6):
            a = np.arctan2(-way[1], -way[0]) + k * np.pi / 3
            xy[first + k] = tuple(corner + way + np.array([np.cos(a), np.sin(a)]))
    general(c, "[C:1](=[O:2])([CH:3]=[CH:4][C:11]1=[CH:12][CH:13]=[CH:14][CH:15]=[CH:16]1)[CH:5]=[CH:6][C:21]1=[CH:22][CH:23]=[CH:24][CH:25]=[CH:26]1", 3.12, 1.75, xy=xy, bond=0.58, middle=True)
