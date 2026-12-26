/* F7, chapter 14: the nitrogen atom on its way through the plane of the hydrogen atoms; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("umbrella-of-ammonia", (function () {
  var S = chbSpace, W = 440, H = 290, BOND = 1.012000, AT = [0.0, 120.0, -120.0];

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
  function shape(h) {                                           // the plane of the hydrogen atoms stays, and the bonds keep their length
    var r = Math.sqrt(BOND * BOND - h * h);
    return [[0, 0, h]].concat(AT.map(function (a) { return [r * Math.cos(a * Math.PI / 180), r * Math.sin(a * Math.PI / 180), 0]; }));
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = shape(v.high / 100), a = p.map(function (q) { return [q[0], q[1], q[2] - p[0][2]]; });
      return { bend: angle(a[1], a[2]), hill: 100 * Math.pow(Math.pow(v.high / 38.1, 2) - 1, 2), say: v.high > 0 ? "above" : v.high < 0 ? "below" : "flat" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 145, scale: 100 }, p = shape(v.high / 100), side = v.tilt >= 0 ? -5 : 5;
      var sheet = [[0.98, 0.98], [0.98, -0.98], [-0.98, -0.98], [-0.98, 0.98]].map(function (q) { var a = S.place(room([q[0], q[1], 0]), o); return t.f2(a.x) + " " + t.f2(a.y); });
      var list = p.map(function (q, i) { return { p: q, r: i ? 0.21 : 0.26, fill: i ? "#FFFFFF" : "#0353C9", ink: i ? "" : "#FFFFFF", word: i || "N" }; });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint([{ z: side, svg: '<path fill="#94A3B8" fill-opacity="0.22" stroke="#94A3B8" d="M' + sheet.join("L") + 'Z"/>' }].concat(balls(list, [[0, 1, 1], [0, 2, 1], [0, 3, 1]], o, t)));
    },
  };
})());
