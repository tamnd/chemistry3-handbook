/* M1, chapter 1: 24 carbon atoms of polyethylene, from bond length, angle and turns; see figure.yaml. The same numbers as figs/M1/_m1_ethene.py. */
chbFigure("btl-chain-of-ethene-turn", (function () {
  var S = chbSpace, W = 460, H = 300, N = 24, BOND = 0.154, OPEN = (180 - 112) * Math.PI / 180;
  var BENDS = [[2, 60], [6, 60], [7, 60], [10, -60], [13, 60], [15, 60], [18, -60]];   // [which of the 21 inner bonds, its turn]; all others stand at 180 degrees
  function minus(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function unit(a) { var n = Math.hypot(a[0], a[1], a[2]); return [a[0] / n, a[1] / n, a[2] / n]; }

  function chain(bends) {
    var turns = [], p, k, u, n, m, a, i, c = Math.cos(OPEN), s = Math.sin(OPEN), half = OPEN / 2;
    for (k = 0; k < N - 3; k++) turns.push(Math.PI);
    for (k = 0; k < bends; k++) turns[BENDS[k][0]] = BENDS[k][1] * Math.PI / 180;
    // The first bond leans by half the angle, so that the stretched chain lies level.
    p = [[0, 0, 0], [BOND * Math.cos(half), -BOND * Math.sin(half), 0], [2 * BOND * Math.cos(half), 0, 0]];
    for (k = 0; k < turns.length; k++) {
      i = p.length; a = turns[k];
      u = unit(minus(p[i - 1], p[i - 2])); n = unit(cross(minus(p[i - 2], p[i - 3]), u)); m = cross(n, u);
      p.push([0, 1, 2].map(function (q) { return p[i - 1][q] + BOND * (u[q] * c + m[q] * s * Math.cos(a) + n[q] * s * Math.sin(a)); }));
    }
    var mid = [0, 1, 2].map(function (q) { return p.reduce(function (z, r) { return z + r[q]; }, 0) / N; });
    // The piece lies with its two ends on a level line, so that it stays in the picture from every side.
    var e = unit(minus(p[N - 1], p[0])), w = cross(e, Math.abs(e[2]) < 0.9 ? [0, 0, 1] : [0, 1, 0]); w = unit(w);
    var up = [-w[0], -w[1], -w[2]], deep = cross(e, up);
    return p.map(function (r) { r = minus(r, mid); return [e, up, deep].map(function (q) { return r[0] * q[0] + r[1] * q[1] + r[2] * q[2]; }); });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn" },
    model: function (v) {
      var p = chain(v.bends), d = minus(p[N - 1], p[0]);
      return { ends: Math.hypot(d[0], d[1], d[2]), say: v.bends === 0 ? "straight" : v.bends < 5 ? "bent" : "loop" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", o = { turn: v.turn, tilt: 15, cx: W / 2, cy: H / 2, scale: 135 }, f2 = t.f2, parts = [], k;
      var at = chain(v.bends).map(function (a) { return S.place(a, o, true); });
      for (k = 1; k < N; k++) parts.push({ z: (at[k - 1].z + at[k].z) / 2, svg: S.line([at[k - 1].x, at[k - 1].y], [at[k].x, at[k].y], "stick", f2) });
      at.forEach(function (p, i) { parts.push({ z: p.z, svg: '<circle class="atom" cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="6.5" fill="' + (i === 0 || i === N - 1 ? "#E8710A" : S.COLOURS.C[0]) + '"/>' }); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) +
        '<text class="lab" x="12" y="18" text-anchor="start">' + (vi ? "màu cam: hai nguyên tử carbon ở hai đầu" : "orange: the carbon atoms at the two ends") + "</text>" +
        '<line class="axis" x1="' + (W - 92) + '" x2="' + (W - 24.5) + '" y1="' + (H - 24) + '" y2="' + (H - 24) + '"/><text class="num" x="' + (W - 58) + '" y="' + (H - 9) + '" text-anchor="middle">' + (vi ? "0,5 nm" : "0.5 nm") + "</text>";
    },
  };
})());
