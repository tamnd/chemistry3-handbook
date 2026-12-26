/* F7, chapter 14: phosphorus pentafluoride, two turns, and the places of the atoms at the start; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("two-places-in-pf5", (function () {
  var S = chbSpace, W = 440, H = 290, PLACES = berry(0);
  var CENTRE = { p: [0, 0, 0], r: 0.27, fill: "#FFA621", word: "P" };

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
  function about(p, k, deg) {                                   // a turn about the axis k (0, 1 or 2), against the clock when it points at you
    var a = deg * Math.PI / 180, i = (k + 1) % 3, j = (k + 2) % 3, q = p.slice();
    q[i] = p[i] * Math.cos(a) - p[j] * Math.sin(a);
    q[j] = p[i] * Math.sin(a) + p[j] * Math.cos(a);
    return q;
  }
  function gap(now, places) {                                   // how far the worst atom is from the nearest place of its kind
    return Math.max.apply(null, now.map(function (p) {
      return Math.min.apply(null, places.map(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }));
    }));
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var g = gap(PLACES.map(function (p) { return about(about(p, 0, v.fold), 2, v.spin); }), PLACES);
      return { gap: g, say: v.spin % 360 === 0 && v.fold % 360 === 0 ? "start" : g >= 0.01 ? "wrong" : v.fold === 180 ? "over" : "round" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 145, scale: 70 }, list = [CENTRE], sticks = [], pieces = [];
      PLACES.forEach(function (p, i) {
        var a = S.place(room(p), o);
        pieces.push({ z: -9, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(o.scale * a.f * 0.3) + '" fill="none" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 4"/>' });
        list.push({ p: about(about(p, 0, v.fold), 2, v.spin), r: 0.25, fill: i < 2 ? "#F6C98A" : "#A9C0F2", word: i + 1 });
        sticks.push([0, i + 1, 1]);
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces.concat(balls(list, sticks, o, t)));
    },
  };
})());
