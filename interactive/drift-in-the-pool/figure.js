/* S14, chapter 8: the zigzag way of one electron of the pool, step by step, without a battery and with one. The 24 directions
   come in pairs that undo each other, so without a battery the way ends where it began. A battery adds a small part to each
   step. The numbers are in figure.yaml. The still twin is figs/S14/s14-08-walk-in-the-pool.py. */
chbFigure("drift-in-the-pool", (function () {
  var W = 420, H = 250, L = 32, X0 = 112, Y0 = 122, PART = 0.1, PLUS = "#BE123C", MINUS = "#1D4ED8", MARK = "#0F6868";
  /* directions in degrees; the second twelve are the first twelve turned round, in another order */
  var HALF = [35, 160, 285, 80, 210, 330, 115, 20, 250, 145, 300, 65], ORDER = [4, 9, 1, 7, 11, 2, 6, 0, 10, 5, 3, 8];
  var WAY = HALF.concat(ORDER.map(function (k) { return HALF[k] + 180; }));
  function soft(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function places(v) {
    var p = [[0, 0]], x = 0, y = 0;
    for (var k = 0; k < v.steps; k++) {
      x += Math.cos(WAY[k] * Math.PI / 180) + PART * v.battery;
      y += Math.sin(WAY[k] * Math.PI / 180);
      p.push([x, y]);
    }
    return p;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = places(v), end = p[p.length - 1][0];
      return { nearer: Math.abs(end) < 1e-9 ? 0 : end, drift: PART * v.battery * v.steps, say: v.steps === 0 ? "start" : v.battery === 0 ? (v.steps === 24 ? "back" : "none") : v.steps === 24 ? "far" : "some" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', '<rect x="10" y="12" width="376" height="200" rx="8" fill="#0D9488" fill-opacity="0.14"/>'], i, j;
      for (i = 0; i < 5; i++) for (j = 0; j < 9; j++) {
        var x = 32 + 40 * j + (i % 2 ? 20 : 0), y = 34 + 39 * i;
        if (x < 378) out.push('<g opacity="0.38"><circle cx="' + x + '" cy="' + y + '" r="10" fill="' + PLUS + '"/><path d="M' + (x - 4.5) + " " + y + "h9M" + x + " " + (y - 4.5) + 'v9" stroke="#fff" stroke-width="2"/></g>');
      }
      var p = places(v).map(function (q) { return [X0 + L * q[0], Y0 - L * q[1]]; }), n = p.length - 1;
      if (n) out.push('<polyline points="' + p.map(function (q) { return f2(q[0]) + "," + f2(q[1]); }).join(" ") + '" fill="none" stroke-width="2" stroke-linejoin="round" ' + soft("stroke", MINUS) + "/>");
      out.push('<circle cx="' + X0 + '" cy="' + Y0 + '" r="8" fill="none" stroke-width="2" stroke-dasharray="3 2" ' + soft("stroke", MINUS) + "/>");
      out.push('<circle cx="' + f2(p[n][0]) + '" cy="' + f2(p[n][1]) + '" r="8" fill="' + MINUS + '" stroke="#fff"/><path d="M' + f2(p[n][0] - 4) + " " + f2(p[n][1]) + 'h8" stroke="#fff" stroke-width="2"/>');
      if (v.battery) {
        out.push('<rect x="392" y="12" width="18" height="200" rx="3" fill="' + PLUS + '"/><path d="M396 112h10M401 107v10" stroke="#fff" stroke-width="2.4"/>');
        if (m.drift > 0.3) {
          var e = X0 + L * m.drift;
          out.push('<path d="M' + X0 + " 228H" + f2(e - 6) + '" stroke-width="3" fill="none" ' + soft("stroke", MARK) + '/><path d="M' + f2(e) + " 228l-9 -5v10Z\" " + soft("fill", MARK) + "/>");
          out.push('<text class="lab" x="' + (X0 - 8) + '" y="233" text-anchor="end">' + (vi ? "trôi" : "drift") + "</text>");
        }
      }
      return out.join("");
    },
  };
})());
