/* O3, chapter 2: cyclopropane in its measured shape, to look along a side of the ring; see figure.yaml. */
chbFigure("twist-in-the-flat-ring", (function () {
  var S = chbSpace, W = 420, H = 250, A = { cx: 210, cy: 125, scale: 50 };
  // the ring lies in the plane z = 0, with its middle at the origin
  var RING = { atoms: [["C", 0, 0.8666, 0], ["C", 0.7505, -0.4333, 0], ["C", -0.7505, -0.4333, 0], ["H", 0, 1.4525, 0.9108], ["H", 0, 1.4525, -0.9108],
    ["H", 1.2579, -0.7262, 0.9108], ["H", 1.2579, -0.7262, -0.9108], ["H", -1.2579, -0.7262, 0.9108], ["H", -1.2579, -0.7262, -0.9108]],
  bonds: [[0, 1, 1], [1, 2, 1], [2, 0, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1], [1, 6, 1], [2, 7, 1], [2, 8, 1]] };
  var SIDES = [[0, 1], [1, 2], [2, 0]], PAIRS = [[3, 5], [5, 7], [7, 3], [4, 6], [6, 8], [8, 4]];

  function deep(p, v) { return Math.min(1, Math.abs(S.view(p, v.turn, v.tilt)[2]) / Math.hypot(p[0], p[1], p[2])); }
  function minus(i, j) { return [1, 2, 3].map(function (k) { return RING.atoms[j][k] - RING.atoms[i][k]; }); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var off = Math.min.apply(null, SIDES.map(function (s) { return Math.acos(deep(minus(s[0], s[1]), v)) * 180 / Math.PI; }));
      return { angle: Math.round(off * 100) / 100, say: off < 3 ? "along" : off < 22 ? "near" : deep([0, 0, 1], v) > 0.996 ? "above" : "free" };
    },
    draw: function (v, m, t) {
      var a = { turn: v.turn, tilt: v.tilt, cx: A.cx, cy: A.cy, scale: A.scale }, parts = S.molecule(RING, a, t.f2);
      PAIRS.forEach(function (p) {
        var ends = p.map(function (i) { return RING.atoms[i].slice(1); }), q = ends.map(function (e) { return S.place(e, a); });
        parts.push({ z: Math.min(q[0].z, q[1].z) - 0.01, svg: '<line x1="' + t.f2(q[0].x) + '" y1="' + t.f2(q[0].y) + '" x2="' + t.f2(q[1].x) + '" y2="' + t.f2(q[1].y) +
          '" stroke="#BE123C" stroke-width="1.6" stroke-dasharray="5 4"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
