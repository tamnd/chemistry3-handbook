"""Packets and bottles with a printed label, for the figures of F4. The brands do not exist."""

from _f4_tags import STRUT, tint


def packet(c, x, y, w, h, head, lines, colour="#0F6868", use=""):
    """A paper packet with its lower left corner at (x, y): a folded top, a coloured band with the head, and lines of
    words, each (words, math). use is a line under the packet."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill="white", width=0.8)
    c.polygon([(x, y + h), (x + 0.12, y + h + 0.2), (x + w - 0.12, y + h + 0.2), (x + w, y + h)], fill=tint(colour, 0.6), width=0.8)
    c.polygon([(x, y + h - 0.55), (x + w, y + h - 0.55), (x + w, y + h), (x, y + h)], fill=tint(colour, 0.84), width=0.6)
    c.text((x + w / 2, y + h - 0.275), STRUT + head)
    for i, (words, math) in enumerate(lines):
        c.label((x + w / 2, y + h - 0.95 - 0.52 * i), words if math else STRUT + words, pos="center", math=math)
    if use:
        c.text((x + w / 2, y - 0.25), use, color="mutedtext")


def bottle(c, x, y, w, h, colour="#0F6868", cap=0.55):
    """A round bottle for tablets with a screw cap, its floor at y and its middle at x. Gives the box of its label."""
    r = w / 2
    c.rounded_rect(x - r, y, x + r, y + h, 0.22, fill=tint(colour, 0.72), width=1.0)
    c.polygon([(x - 0.62 * r, y + h), (x + 0.62 * r, y + h), (x + 0.62 * r, y + h + 0.14), (x - 0.62 * r, y + h + 0.14)],
              fill=tint(colour, 0.72), width=0.8)
    c.rounded_rect(x - 0.8 * r, y + h + 0.14, x + 0.8 * r, y + h + 0.14 + cap, 0.07, fill="white", width=1.0)
    for k in range(1, 12):
        u = x - 0.8 * r + 1.6 * r * k / 12
        c.segment((u, y + h + 0.2), (u, y + h + 0.08 + cap), color="muted", width=0.5)
    box = (x - r + 0.04, y + 0.3, x + r - 0.04, y + h - 0.35)
    c.polygon([(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])], fill="white", width=0.7)
    return box
