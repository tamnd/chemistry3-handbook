/* F7, chapter 14: one step from a form, with the pivot that you choose; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("check-one-step", (function () {
  var S = chbSpace, W = 440, H = 290, THREE = [1, 4, 5];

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
  function berry(s) {                                           // two on the axis, the pivot, two in the triangle; s goes from 0 to 1
    var a = (90 - 30 * s) * Math.PI / 180, b = (60 + 30 * s) * Math.PI / 180, L = 1.577, R = 1.534, p = L + (R - L) * s, q = R + (L - R) * s;
    return [[-p * Math.cos(a), 0, p * Math.sin(a)], [-p * Math.cos(a), 0, -p * Math.sin(a)], [R, 0, 0], [-q * Math.cos(b), q * Math.sin(b), 0], [-q * Math.cos(b), -q * Math.sin(b), 0]];
  }
  function long(p) { return Math.hypot(p[0], p[1], p[2]); }
  function angle(p, q) { return Math.acos(Math.max(-1, Math.min(1, (p[0] * q[0] + p[1] * q[1] + p[2] * q[2]) / long(p) / long(q)))) * 180 / Math.PI; }
  function about(p, k, deg) {                                   // a turn about the axis k (0, 1 or 2), against the clock when it points at you
    var a = deg * Math.PI / 180, i = (k + 1) % 3, j = (k + 2) % 3, q = p.slice();
    q[i] = p[i] * Math.cos(a) - p[j] * Math.sin(a);
    q[j] = p[i] * Math.sin(a) + p[j] * Math.cos(a);
    return q;
  }
  function shape(v) {                                           // the atoms 1 to 5, with 2 and 3 on the axis at the start
    var k = v.pivot - 1, p = berry(v.step / 100).map(function (q) { return about(q, 2, 120 * k); }), out = [];
    [2, 3, THREE[k], THREE[(k + 1) % 3], THREE[(k + 2) % 3]].forEach(function (n, i) { out[n - 1] = p[i]; });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { var p = shape(v); return { axis: angle(p[1], p[2]), say: v.step === 0 ? "rest" : v.step === 100 ? "end" : "way" }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 145, scale: 70 }, list = [{ p: [0, 0, 0], r: 0.27, fill: "#FFA621", word: "P" }];
      shape(v).forEach(function (p, i) { list.push({ p: p, r: 0.25, fill: i === 1 || i === 2 ? "#F6C98A" : "#A9C0F2", word: i + 1, ring: i + 1 === THREE[v.pivot - 1] }); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(balls(list, [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1]], o, t));
    },
  };
})());
