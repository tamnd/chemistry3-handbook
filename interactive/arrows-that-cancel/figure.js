/* P1, chapter 11: a molecule AX2 with the bend that the reader chooses. Below it the arrows of the two bonds stand tip to
   tail, and their sum leads from the start to the end. */
chbFigure("arrows-that-cancel", (function () {
  var W = 420, H = 280, LONG = 78, UNIT = 48;

  function arrow(t, x, y, x2, y2, style, width) {
    var dx = x2 - x, dy = y2 - y, l = Math.sqrt(dx * dx + dy * dy);
    if (l < 2) return "";
    dx /= l; dy /= l;
    var h = Math.min(9, 0.6 * l), bx = x2 - h * dx, by = y2 - h * dy;
    return '<line x1="' + t.f2(x) + '" y1="' + t.f2(y) + '" x2="' + t.f2(bx) + '" y2="' + t.f2(by) + '" style="stroke:' + style +
      ";stroke-width:" + width + '"/><polygon points="' + t.f2(x2) + "," + t.f2(y2) + " " + t.f2(bx - 0.45 * h * dy) + "," +
      t.f2(by + 0.45 * h * dx) + " " + t.f2(bx + 0.45 * h * dy) + "," + t.f2(by - 0.45 * h * dx) + '" style="fill:' + style + '"/>';
  }
  function ball(t, x, y, r, letter) {
    return '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + r + '" fill="#ffffff" stroke="#1a1a1a"/>' +
      '<text class="lab" style="fill:#1a1a1a" x="' + t.f2(x) + '" y="' + t.f2(y + 4) + '" text-anchor="middle">' + letter + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var times = v.angle === 180 ? 0 : 2 * Math.cos(v.angle * Math.PI / 360);
      if (v.angle === 120) times = 1;
      return { sum: times * v.size, times: times, say: times === 0 ? "zero" : times === 1 ? "same" : times < 1 ? "small" : "large" };
    },
    draw: function (v, m, t) {
      var a = v.angle * Math.PI / 360, s = Math.sin(a), c = Math.cos(a), x = 115, y = 95, out = "";
      out += '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [-1, 1].forEach(function (k) {
        out += '<line class="stick" x1="' + x + '" y1="' + y + '" x2="' + t.f2(x + k * LONG * s) + '" y2="' + t.f2(y + LONG * c) + '"/>';
      });
      out += ball(t, x, y, 17, "A") + ball(t, x - LONG * s, y + LONG * c, 14, "X") + ball(t, x + LONG * s, y + LONG * c, 14, "X");
      var px = 320, py = 60, l = UNIT * v.size, off = v.angle > 172 ? 5 : 0;
      out += arrow(t, px, py, px - l * s, py + l * c, "currentColor", 1.6);
      out += arrow(t, px - l * s, py + l * c + off, px, py + 2 * l * c + off, "currentColor", 1.6);
      out += arrow(t, px, py, px, py + 2 * l * c, "var(--accent, #0f6868)", 3.2);
      return out;
    },
  };
})());
