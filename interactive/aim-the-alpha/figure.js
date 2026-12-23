/* S13, chapter 2: one alpha particle past a gold nucleus, its way computed in small steps with a push of one over the square of the
   distance. Lengths are in widths of the nucleus. See figure.yaml. */
chbFigure("aim-the-alpha", (function () {
  var W = 400, H = 260, S = 15, CX = 210, CY = 200, HEAD = 2.11, PLUS = "#BE123C", WAY = "#4B5563", BACK = "#B45309";
  var WORDS = { en: "nucleus", vi: "hạt nhân" };

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var half = v.aim > 0 ? Math.atan(HEAD / (2 * v.aim)) : Math.PI / 2, turn = 2 * half * 180 / Math.PI;
      return { turn: Math.round(turn), near: Math.round(5 * HEAD * (1 + 1 / Math.sin(half))) / 10, say: turn < 30 ? "bend" : turn < 90 ? "much" : "back" };
    },
    draw: function (v, m, t) {
      /* The start lies far out, and the way is drawn where it is in the picture. */
      var x = -300, y = v.aim, u = 1, w = 0, k = HEAD / 2, r, h, path = "", px, py, n = 0, colour = m.turn > 90 ? BACK : WAY;
      if (v.aim === 0) path = "M20 " + CY + "H" + (CX - HEAD * S).toFixed(1) + "V" + (CY + 4) + "H26";
      while (v.aim > 0 && n < 20000 && (x * u + y * w < 0 || Math.sqrt(x * x + y * y) < 40)) {
        r = Math.sqrt(x * x + y * y); h = 0.01 * r;
        u += k * x * h / (2 * r * r * r); w += k * y * h / (2 * r * r * r);
        x += u * h; y += w * h;
        r = Math.sqrt(x * x + y * y);
        u += k * x * h / (2 * r * r * r); w += k * y * h / (2 * r * r * r);
        px = CX + S * x; py = CY - S * y; n += 1;
        if (px > 20 && px < W - 6 && py > 6 && py < H - 6 && n % 3 === 0) path += (path ? "L" : "M") + px.toFixed(1) + " " + py.toFixed(1);
      }
      return ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>',
        '<line class="grid" x1="20" x2="' + (W - 6) + '" y1="' + CY + '" y2="' + CY + '" stroke-dasharray="3 4"/>',
        '<path d="' + path + '" fill="none" stroke-width="2.2" style="' + ink("stroke", colour) + '"/>',
        '<circle cx="14" cy="' + (CY - S * v.aim).toFixed(1) + '" r="6" style="' + ink("fill", PLUS) + '"/>',
        '<circle cx="' + CX + '" cy="' + CY + '" r="' + S / 2 + '" style="' + ink("fill", PLUS) + '"/>',
        '<text class="lab" x="' + (CX + 12) + '" y="' + (CY + 22) + '">' + (WORDS[t.lang] || WORDS.en) + "</text>"].join("");
    },
  };
})());
