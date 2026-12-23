/* S14, chapter 5: a molecule with two equal bonds and an arrow beside each bond. At the right the two arrows are laid one after
   the other, and the thick arrow leads from the start to the end. */
chbFigure("add-the-arrows", (function () {
  var W = 420, H = 205, LONG = 84, UNIT = 40, STEP = "#6D28D9";

  function arrow(t, x, y, x2, y2, stroke, width) {
    var dx = x2 - x, dy = y2 - y, l = Math.sqrt(dx * dx + dy * dy);
    if (l < 2) return "";
    dx /= l; dy /= l;
    var h = Math.min(10, 0.6 * l), bx = x2 - h * dx, by = y2 - h * dy;
    return '<line x1="' + t.f2(x) + '" y1="' + t.f2(y) + '" x2="' + t.f2(bx) + '" y2="' + t.f2(by) + '" stroke="' + stroke.hex + '" style="stroke:' + stroke.css +
      '" stroke-width="' + width + '"/><polygon points="' + t.f2(x2) + "," + t.f2(y2) + " " + t.f2(bx - 0.45 * h * dy) + "," + t.f2(by + 0.45 * h * dx) + " " +
      t.f2(bx + 0.45 * h * dy) + "," + t.f2(by - 0.45 * h * dx) + '" fill="' + stroke.hex + '" style="fill:' + stroke.css + '"/>';
  }
  var THIN = { hex: STEP, css: "color-mix(in srgb, " + STEP + " 72%, var(--ink, #1a1a1a))" }, THICK = { hex: "#0f6868", css: "var(--accent, #0f6868)" };
  function ball(t, x, y, r, sign) {
    return '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + r + '" fill="#ffffff" stroke="#1a1a1a"/><text class="lab" text-anchor="middle" style="fill:#1a1a1a" x="' +
      t.f2(x) + '" y="' + t.f2(y + 5) + '">' + sign + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var times = v.angle === 180 ? 0 : v.angle === 120 ? 1 : 2 * Math.cos(v.angle * Math.PI / 360);
      return { sum: times * v.size, say: times === 0 ? "zero" : times === 1 ? "same" : times < 1 ? "short" : "long" };
    },
    draw: function (v, m, t) {
      var a = v.angle * Math.PI / 360, s = Math.sin(a), c = Math.cos(a), x = 118, y = 82, vi = t.lang === "vi", l = 0.62 * UNIT * v.size, out = "";
      out += '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [-1, 1].forEach(function (k) {
        out += '<line class="stick" x1="' + x + '" y1="' + y + '" x2="' + t.f2(x + k * LONG * s) + '" y2="' + t.f2(y + LONG * c) + '"/>';
        /* the arrow beside the bond, on the outer side */
        var mx = x + k * (0.5 * LONG * s + 27 * c), my = y + 0.5 * LONG * c - 27 * s;
        out += arrow(t, mx - k * l * s / 2, my - l * c / 2, mx + k * l * s / 2, my + l * c / 2, THIN, 2);
        out += ball(t, x + k * LONG * s, y + LONG * c, 15, "\u03b4+");
      });
      out += ball(t, x, y, 19, "\u03b4\u2212");
      /* the walk */
      var px = 335, py = 40, u = UNIT * v.size, side = v.angle > 170 ? 6 : 0;
      out += '<circle cx="' + px + '" cy="' + py + '" r="4" fill="currentColor"/>';
      out += '<text class="lab" x="' + (px + 10) + '" y="' + (py - 8) + '">' + (vi ? "xuất phát" : "start") + "</text>";
      out += arrow(t, px, py, px - u * s, py + u * c, THIN, 2);
      out += arrow(t, px - u * s, py + u * c + side, px, py + 2 * u * c + side, THIN, 2);
      out += arrow(t, px, py, px, py + 2 * u * c, THICK, 4);
      return out;
    },
  };
})());
