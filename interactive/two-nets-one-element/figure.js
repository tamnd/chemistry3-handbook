/* S14, chapter 11: a piece of diamond and a piece of graphite at the same scale, turned together; the numbers are in figure.yaml.
   The still twin is figs/S14/s14-11-two-nets-one-element.py. */
chbFigure("two-nets-one-element", (function () {
  var S = chbSpace, W = 420, H = 290, EDGE = 3.5668, FLAT = 1.4226, GAP = 3.3555, INK = "#30363D", RAD = Math.PI / 180;
  function pairs(p, d) {
    var out = [], i, j;
    for (i = 0; i < p.length; i++) for (j = i + 1; j < p.length; j++) if (Math.abs(Math.hypot(p[i][0] - p[j][0], p[i][1] - p[j][1], p[i][2] - p[j][2]) - d) < 0.05) out.push([i, j]);
    return out;
  }
  // an atom with one line only is left out
  function net(p, d) {
    var b = pairs(p, d), n = p.map(function () { return 0; });
    b.forEach(function (x) { n[x[0]]++; n[x[1]]++; });
    var q = p.filter(function (x, i) { return n[i] > 1; });
    return { p: q, links: pairs(q, d) };
  }
  var DIAMOND = (function () {
    var p = [], i, j, k;
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) for (k = 0; k < 3; k++) {
      [[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5]].forEach(function (f) {
        [0, 0.25].forEach(function (s) {
          var q = [i + f[0] + s, j + f[1] + s, k + f[2] + s];
          if (Math.max(q[0], q[1], q[2]) > 2) return;
          q = q.map(function (x) { return EDGE * (x - 1); });
          if (Math.abs(q[0]) + Math.abs(q[1]) + Math.abs(q[2]) < 7) p.push(q);
        });
      });
    }
    return net(p, EDGE * Math.sqrt(3) / 4);
  })();
  var GRAPHITE = (function () {
    var p = [], w = FLAT * Math.sqrt(3), i, j, k;
    for (k = -1; k < 2; k++) for (j = -3; j < 4; j++) for (i = -4; i < 5; i++) {
      [0, FLAT].forEach(function (up) {
        var x = i * w + (j % 2 ? w / 2 : 0), z = j * 1.5 * FLAT + up - FLAT / 2;
        if (Math.hypot(x, z) < 4.7) p.push([x, k * GAP, z + (k ? 0 : FLAT)]);
      });
    }
    return net(p, FLAT);
  })();

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.abs(v.tilt);
      return { seen: 100 * GAP * Math.cos(v.tilt * RAD), say: a <= 14 ? "along" : a < 64 ? "slant" : "above" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [[DIAMOND, 104, vi ? "kim cương" : "diamond"], [GRAPHITE, 308, vi ? "than chì" : "graphite"]].forEach(function (g) {
        var o = { turn: v.turn, tilt: v.tilt, cx: g[1], cy: 132, scale: 19 }, parts = [];
        var p = g[0].p.map(function (q) { return S.place(q, o, true); });
        function pale(z) { return f2(Math.max(0.3, Math.min(1, 0.65 + 0.08 * z))); }
        g[0].links.forEach(function (b) {
          var a = p[b[0]], e = p[b[1]], z = (a.z + e.z) / 2;
          parts.push({ z: z, svg: '<line x1="' + f2(a.x) + '" y1="' + f2(a.y) + '" x2="' + f2(e.x) + '" y2="' + f2(e.y) + '" stroke="' + INK + '" stroke-width="2.4" opacity="' + pale(z) + '"/>' });
        });
        p.forEach(function (a) { parts.push({ z: a.z + 0.01, svg: '<circle cx="' + f2(a.x) + '" cy="' + f2(a.y) + '" r="' + 4 + '" fill="' + INK + '" opacity="' + pale(a.z) + '"/>' }); });
        out += S.paint(parts) + '<text class="lab" x="' + g[1] + '" y="282" text-anchor="middle">' + g[2] + "</text>";
      });
      return out;
    },
  };
})());
