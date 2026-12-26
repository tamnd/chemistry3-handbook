/* B2, chapter 12: the cluster that splits water, from the entry 3WU2 of the Protein Data Bank. See figure.yaml. */
chbFigure("cluster-with-four-manganese", (function () {
  var S = chbSpace, W = 420, H = 330, SCALE = 38, GREEN = "#16A34A";
  // places in angstroms, moved to the middle of the ten atoms and turned; the same list as CLUSTER in figs/B2/_b2_12.py
  var ATOMS = [["O", 2.183, -0.466, 0.460, "O"], ["Ca", 0.662, 0.452, 2.054, "Ca"], ["Mn", 1.470, -1.891, -0.485, "Mn1"], ["O", 0.096, 1.649, -0.102, "O"],
    ["Mn", 1.857, 0.888, -1.084, "Mn2"], ["O", 0.805, -0.813, -1.814, "O"], ["Mn", -0.951, 0.273, -0.957, "Mn3"], ["O", -2.468, 1.329, -0.065, "O"],
    ["Mn", -2.949, -0.285, 1.173, "Mn4"], ["O", -0.704, -1.136, 0.819, "O"]];
  var SIZE = { Mn: 0.42, Ca: 0.48, O: 0.3 }, FILL = { Mn: "#7C3AED", Ca: "#15803D", O: S.COLOURS.O[0] };
  var PAIRS = [[2, 4], [4, 6], [6, 8], [2, 6]], EDGES = [];
  function far(a, b) { return Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]); }
  ATOMS.forEach(function (a, i) {
    ATOMS.forEach(function (b, j) { if (a[0] === "O" && b[0] !== "O" && far(a, b) < 2.7) EDGES.push([i, j]); });
  });
  function pair(v) { return PAIRS[Math.max(1, Math.min(4, Math.round(v.pair))) - 1]; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = pair(v), d = far(ATOMS[p[0]], ATOMS[p[1]]);
      return { distance: d, say: p[1] === 8 ? "outside" : d < 3 ? "cube" : "far" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 158, scale: SCALE }, out = [], p = pair(v);
      var spot = ATOMS.map(function (a) { return S.place([a[1], a[2], a[3]], o); });
      function stick(i, j, style, z) {
        var a = ATOMS[i], b = ATOMS[j], d = far(a, b), e = [SIZE[a[0]] / d, 1 - SIZE[b[0]] / d].map(function (s) {
          return S.place([1, 2, 3].map(function (k) { return a[k] + s * (b[k] - a[k]); }), o);
        });
        out.push({ z: z === undefined ? (spot[i].z + spot[j].z) / 2 : z, svg: '<line x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' + t.f2(e[1].y) + '" ' + style + "/>" });
      }
      EDGES.forEach(function (e) {
        var long = far(ATOMS[e[0]], ATOMS[e[1]]) > 2.6;
        stick(e[0], e[1], 'stroke="#8A94A3" stroke-width="4"' + (long ? ' stroke-dasharray="5 5"' : ""));
      });
      stick(p[0], p[1], 'stroke="' + GREEN + '" stroke-width="7" stroke-opacity="0.75" stroke-linecap="round"');
      ATOMS.forEach(function (a, i) {
        var q = spot[i], r = SIZE[a[0]] * SCALE * q.f, f = a[4].length > 2 ? 0.95 * r : 1.05 * r, lit = i === p[0] || i === p[1];
        out.push({ z: q.z, svg: '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r) + '" fill="' + FILL[a[0]] + '"' + (lit ? ' style="stroke-width:3;stroke:' + GREEN + '"' : "") + "/>" +
          '<text class="symbol" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 0.36 * f) + '" font-size="' + t.f2(f) + '" fill="#FFFFFF" text-anchor="middle">' + a[4] + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) +
        '<text class="lab" x="210" y="320" text-anchor="middle">' + ATOMS[p[0]][4] + (t.lang === "vi" ? " và " : " and ") + ATOMS[p[1]][4] + "</text>";
    }
  };
})());
