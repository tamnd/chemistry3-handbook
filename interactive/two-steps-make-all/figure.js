/* F7, chapter 13: a lattice and the points that two steps of your choice reach; see figure.yaml. */
chbFigure("two-steps-make-all", (function () {
  var W = 440, H = 300, A = 40, OX = 216, OY = 152;

  function arrow(p, q, colour, width, t) {                      // an arrow on the page, with its head
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 6 + 1.4 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 0.6 * L * Math.cos(a)) + '" y2="' + t.f2(q[1] - 0.6 * L * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"/>' +
      '<path fill="' + colour + '" d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.45) + "L" + back(-0.45) + 'Z"/>';
  }
  function put(i, j) { return [OX + A * (i + 0.32 * j), OY - A * 0.88 * j]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.abs(v.p * v.s - v.q * v.r);
      return { area: n, share: n ? 100 / n : 0, say: n === 0 ? "line" : n === 1 ? "all" : "miss" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', n = v.p * v.s - v.q * v.r, i, j, at, a = put(v.p, v.q), b = put(v.r, v.s), c = put(v.p + v.r, v.q + v.s), o = put(0, 0);
      if (n) out += '<path fill="#F3D9A4" d="M' + [o, a, c, b].map(function (e) { return t.f2(e[0]) + " " + t.f2(e[1]); }).join("L") + 'Z"/>';
      for (j = -4; j < 5; j++) {
        for (i = -8; i < 9; i++) {
          at = put(i, j);
          if (at[0] < 10 || at[0] > W - 10 || at[1] < 8 || at[1] > H - 8) continue;
          var yes = n && (i * v.s - j * v.r) % n === 0 && (j * v.p - i * v.q) % n === 0;
          if (!n) yes = [-8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8].some(function (x) { return [-8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8].some(function (y) { return x * v.p + y * v.r === i && x * v.q + y * v.s === j; }); });
          out += '<circle cx="' + t.f2(at[0]) + '" cy="' + t.f2(at[1]) + '" r="' + (yes ? "5" : "4") + '" ' + (yes ? 'fill="#1D4ED8"' : 'fill="#FFFFFF" stroke="#6B7280" stroke-width="1.6"') + "/>";
        }
      }
      if (v.p || v.q) out += arrow(o, a, "#BE123C", 3, t);
      if (v.r || v.s) out += arrow(o, b, "#BE123C", 3, t);
      return out;
    },
  };
})());
