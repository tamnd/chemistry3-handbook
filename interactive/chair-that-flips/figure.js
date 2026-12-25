/* F7, chapter 14: cyclohexane on its way from one chair to the other; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("chair-that-flips", (function () {
  var S = chbSpace, W = 440, H = 290, WIDE = 2.52, LONG = 1.53, FOLD = 50 * Math.PI / 180, SIDE = [0, 1, 0, 1, 0, 1];

  function room(p) { return [p[1], p[2], p[0]]; }               // in this volume x is to the reader, y to the right, z up
  function balls(list, sticks, o, t) {                          // list: {p, r, fill, word, ink, ring}; sticks: [i, j, how many lines, look]
    var out = [], at = list.map(function (b) { return S.place(room(b.p), o); });
    sticks.forEach(function (s) {
      var a = list[s[0]], b = list[s[1]], d = Math.hypot(a.p[0] - b.p[0], a.p[1] - b.p[1], a.p[2] - b.p[2]), k, e;
      e = [Math.min(0.49, a.r / d), 1 - Math.min(0.49, b.r / d)].map(function (w) { return S.place(room(a.p.map(function (x, i) { return x + w * (b.p[i] - x); })), o); });
      var dx = e[1].x - e[0].x, dy = e[1].y - e[0].y, n = Math.hypot(dx, dy) || 1;
      for (k = 0; k < s[2]; k++) {
        var g = (2 * k - s[2] + 1) * 3.2 / n;
        out.push({ z: (at[s[0]].z + at[s[1]].z) / 2 - 0.01, svg: "<line " + (s[3] || 'class="stick"') + ' x1="' + t.f2(e[0].x - g * dy) + '" y1="' + t.f2(e[0].y + g * dx) + '" x2="' + t.f2(e[1].x - g * dy) + '" y2="' + t.f2(e[1].y + g * dx) + '"/>' });
      }
    });
    list.forEach(function (b, i) {
      var r = o.scale * at[i].f * b.r, q = 'cx="' + t.f2(at[i].x) + '" cy="' + t.f2(at[i].y) + '"', svg = '<circle class="atom" ' + q + ' r="' + t.f2(r) + '" fill="' + b.fill + '"/>';
      if (b.ring) svg += "<circle " + q + ' r="' + t.f2(r + 5) + '" fill="none" stroke="#15803D" stroke-width="3"/>';
      if (b.word) svg += '<text class="symbol" x="' + t.f2(at[i].x) + '" y="' + t.f2(at[i].y + 0.4 * r) + '" font-size="' + t.f2(1.15 * r) + '" fill="' + (b.ink || "#1F2328") + '" text-anchor="middle">' + b.word + "</text>";
      out.push({ z: at[i].z, svg: svg });
    });
    return out;
  }
  function long(p) { return Math.hypot(p[0], p[1], p[2]); }
  function angle(p, q) { return Math.acos(Math.max(-1, Math.min(1, (p[0] * q[0] + p[1] * q[1] + p[2] * q[2]) / long(p) / long(q)))) * 180 / Math.PI; }
  function sub(p, q) { return [p[0] - q[0], p[1] - q[1], p[2] - q[2]]; }
  function cross(p, q) { return [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]; }
  function unit(p) { var d = long(p); return [p[0] / d, p[1] / d, p[2] / d]; }
  function ring(s) {                                            // first the one end folds over, then the other; no bond changes its length
    var a = FOLD * (1 - 2 * Math.min(1, 2 * s)), b = -FOLD * (1 - 2 * Math.max(0, 2 * s - 1)), h = LONG / 2, w = WIDE / 2, out = Math.sqrt(LONG * LONG - w * w);
    return [[0, h + out * Math.cos(a), out * Math.sin(a)], [w, h, 0], [w, -h, 0], [0, -h - out * Math.cos(b), out * Math.sin(b)], [-w, -h, 0], [-w, h, 0]];
  }
  function hydrogens(p) {                                       // two on each carbon atom, one on each side of the ring
    return p.map(function (c, k) {
      var u = unit(sub(p[(k + 1) % 6], c)), w = unit(sub(p[(k + 5) % 6], c)), n = unit(cross(w, u)), b = unit([-u[0] - w[0], -u[1] - w[1], -u[2] - w[2]]), a = 54 * Math.PI / 180;
      return [1, -1].map(function (s) { return c.map(function (x, i) { return x + 1.09 * (Math.cos(a) * b[i] + s * Math.sin(a) * n[i]); }); });
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = ring(v.flip / 100), h = hydrogens(p), axis = [0, 0, 0], up = 0;
      p.forEach(function (q, k) { var c = cross(q, p[(k + 1) % 6]); axis = axis.map(function (x, i) { return x + c[i]; }); });
      axis = unit(axis);
      p.forEach(function (q, k) { var d = unit(sub(h[k][SIDE[k]], q)); if (Math.abs(d[0] * axis[0] + d[1] * axis[1] + d[2] * axis[2]) > 0.9) up++; });
      return { up: up, bend: Math.max(angle(sub(p[0], p[1]), sub(p[2], p[1])), angle(sub(p[3], p[2]), sub(p[1], p[2]))),
        say: v.flip === 0 ? "first" : v.flip === 100 ? "last" : v.flip === 50 ? "boat" : v.flip < 50 ? "one" : "two" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 145, scale: 47 }, p = ring(v.flip / 100), list = [], sticks = [];
      p.forEach(function (q, k) { list.push({ p: q, r: 0.23, fill: "#9CA3AF" }); sticks.push([k, (k + 1) % 6, 1, 'class="stick" style="stroke-width:5"']); });
      hydrogens(p).forEach(function (two, k) { two.forEach(function (q, j) { sticks.push([k, list.length, 1]); list.push({ p: q, r: 0.2, fill: j === SIDE[k] ? "#1F2937" : "#FFFFFF" }); }); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(balls(list, sticks, o, t));
    },
  };
})());
