/* F7, chapter 13: the oxygen atoms round one screw axis of ice, and a copy that you mirror, turn and push; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("ice-and-its-moves", (function () {
  var S = chbSpace, W = 440, H = 340, R = 2.601540313, C = 7.346, RING = [[30, 4.127], [30, 6.892], [90, 0.454], [90, 3.219], [150, 4.127], [150, 6.892], [210, 0.454], [210, 3.219], [270, 4.127], [270, 6.892], [330, 0.454], [330, 3.219]];

  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function spot(deg, h) { var a = deg * Math.PI / 180; return [R * Math.cos(a), h, -R * Math.sin(a)]; }
  function moved(v, q, up) { return spot((v.mirror ? -q[0] : q[0]) + v.by, q[1] + up / 100 * C); }
  function worst(v, up) {
    return Math.max.apply(null, RING.map(function (q) {
      var p = moved(v, q, up), least = 99;
      RING.forEach(function (s) { [-3, -2, -1, 0, 1, 2, 3].forEach(function (k) { var b = spot(s[0], s[1] + k * C); least = Math.min(least, Math.hypot(p[0] - b[0], p[1] - b[1], p[2] - b[2])); }); });
      return least < 1e-9 ? 0 : least;
    }));
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var g = worst(v, v.up);
      return { push: C * v.up / 100, gap: g, say: !v.mirror && !v.by && !v.up ? "start" : g === 0 ? "fits" : worst(v, v.up + 50) === 0 ? "needs" : "wrong" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 170, scale: 25 }, pieces = [], places = [], low = -0.6, high = 1.1 * C;
      function down(p) { return [p[0], p[1] - 0.5 * C, p[2]]; }
      [-1, 0, 1].forEach(function (k) { RING.forEach(function (q) { var h = q[1] + k * C; if (h > low && h < high) places.push([q[0], h]); }); });
      places.forEach(function (p, i) {
        places.slice(i + 1).forEach(function (q) {
          var a = down(spot(p[0], p[1])), b = down(spot(q[0], q[1]));
          if (Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) < 2.9) pieces = pieces.concat(seg(a, b, o, t, 'stroke="#CBD5E1" stroke-width="4"'));
        });
      });
      pieces = pieces.concat(seg([0, -5, 0], [0, 5, 0], o, t, 'stroke="#1D4ED8" stroke-width="2"'));
      places.forEach(function (p) { var q = S.place(down(spot(p[0], p[1])), o); pieces.push({ z: q.z + 0.1, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(7 * q.f) + '" fill="#64748B"/>' }); });
      places.forEach(function (p) {
        var c = moved(v, p, v.up), q;
        if (c[1] > high) return;
        q = S.place(down(c), o);
        pieces.push({ z: q.z + 0.2, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(10.5 * q.f) + '" fill="none" stroke="' + (m.gap === 0 ? "#15803D" : "#BE123C") + '" stroke-width="2.4"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
