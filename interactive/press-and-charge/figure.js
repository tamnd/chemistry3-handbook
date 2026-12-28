/* M2, Chapter 14: a pressed plate of quartz with a twin in it; see figure.yaml. */
chbFigure("press-and-charge", (function () {
  var W = 440, H = 340, ROWS = 10, X = 130, Y = 20, WIDE = 180, STEP = 25, BLUE = "#1D4ED8", GREEN = "#4D7C0F", RED = "#BE123C";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function arrow(x1, x2, y, hex, width) {
    var d = x2 > x1 ? -1 : 1, h = 3 + 1.4 * width;
    return '<path fill="none" stroke-width="' + width + '" ' + ink("stroke", hex) + ' d="M' + x1 + " " + y + "H" + x2 + "M" + (x2 + h * d) + " " + (y - h * 0.7) + "L" + x2 + " " + y + "L" + (x2 + h * d) + " " + (y + h * 0.7) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.twin;
      return { charge: 100 - 20 * n, say: n === 0 ? "one" : n < 5 ? "part" : n === 5 ? "none" : n < 10 ? "less" : "other" };
    },
    draw: function (v, m) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], own = ROWS - v.twin, mid = X + WIDE / 2, j, s, y, hex;
      [[0, own, BLUE], [own, v.twin, GREEN]].forEach(function (p) {
        if (p[1]) out.push('<rect x="' + X + '" y="' + (Y + STEP * p[0]) + '" width="' + WIDE + '" height="' + STEP * p[1] + '" fill="' + p[2] + '" fill-opacity="0.16" stroke-width="1.5" ' + ink("stroke", "#4B5563") + "/>");
      });
      for (j = 0; j < ROWS; j++) {
        s = j < own ? 1 : -1;
        hex = j < own ? BLUE : GREEN;
        y = Y + STEP * (j + 0.5);
        out.push(arrow(mid - 42 * s, mid + 42 * s, y, hex, 2), text(mid + 74 * s, y + 5, "+"), text(mid - 74 * s, y + 5, "\u2212"));
      }
      out.push(arrow(66, 116, Y + 125, "#4B5563", 5), arrow(W - 66, W - 116, Y + 125, "#4B5563", 5));
      if (m.charge) out.push(arrow(mid - 0.9 * m.charge, mid + 0.9 * m.charge, 305, RED, 4));
      else out.push('<circle cx="' + mid + '" cy="305" r="8" fill="none" stroke-width="3" ' + ink("stroke", RED) + "/>");
      return out.join("");
    },
  };
})());
