/* O2, chapter 8: propene and propenal with the calculated charge on their skin. The still twin is figs/O2/o2-08-plus-moves-two-carbons.py. The model is
   that of figs/O2/_o2_charge.py: point charges at the nuclei, a skin at 1.2 times the radius of each atom, and the steps 0.02, 0.05, 0.10, 0.16 and
   0.24 e/angstrom on both sides. The charges come from data/O1/charges-o1 (propene) and data/O2/propenal-charges. */
chbFigure("enone-map-turn", (function () {
  var S = chbSpace, W = 420, H = 262, SCALE = 22, STEP = 0.15, SKIN = 1.2;
  var RADIUS = { H: 1.10, C: 1.70, O: 1.52 }, STEPS = [0.02, 0.05, 0.10, 0.16, 0.24];
  var RED = ["#F6DEE4", "#ECBAC6", "#E297A9", "#D9738C", "#CF506F"], BLUE = ["#DFE6FA", "#BDCCF4", "#9CB1EE", "#7A97E8", "#587CE2"];
  // symbol, x, y, z in angstroms, charge in e; the far carbon atom lies at the left
  var MOLECULES = [
    { key: "propene", x: 106, bonds: [[0, 1, 1], [1, 2, 2], [0, 3, 1], [0, 4, 1], [0, 5, 1], [1, 6, 1], [2, 7, 1], [2, 8, 1]],
      atoms: [["C", 1.179, 0.571, 0, -0.363], ["C", 0.185, -0.543, 0, 0.169], ["C", -1.142, -0.366, 0, -0.627], ["H", 1.815, 0.502, 0.887, 0.102], ["H", 1.815, 0.502, -0.887, 0.103],
        ["H", 0.698, 1.555, 0, 0.124], ["H", 0.585, -1.555, 0, 0.064], ["H", -1.587, 0.623, 0, 0.231], ["H", -1.815, -1.219, 0, 0.197]] },
    { key: "propenal", x: 314, bonds: [[0, 1, 2], [1, 2, 1], [2, 3, 2], [0, 4, 1], [0, 5, 1], [1, 6, 1], [2, 7, 1]],
      atoms: [["C", -1.364, -0.626, 0, -0.403], ["C", -0.019, -0.633, 0, -0.121], ["C", 0.719, 0.639, 0, 0.437], ["O", 1.936, 0.707, 0, -0.469],
        ["H", -1.936, -1.549, 0, 0.205], ["H", -1.902, 0.317, 0, 0.183], ["H", 0.564, -1.547, 0, 0.15], ["H", 0.086, 1.549, 0, 0.018]] }];

  // On a grid round the molecule: how far inside the outline each point is, and the potential on the front of the skin there.
  function skin(mol, v) {
    var at = mol.atoms.map(function (a) { return S.view([a[1], a[2], a[3]], v.turn, v.tilt); });
    var r = mol.atoms.map(function (a) { return SKIN * RADIUS[a[0]]; }), n = at.length, half = 4.8, nx = Math.round(2 * half / STEP) + 1;
    var inside = new Float64Array(nx * nx), pot = new Float64Array(nx * nx);
    for (var j = 0; j < nx; j++) {
      for (var i = 0; i < nx; i++) {
        var x = -half + i * STEP, y = -half + j * STEP, front = -1e9, best = -1e9, near = 0, k, d2 = [];
        for (k = 0; k < n; k++) {
          d2.push((x - at[k][0]) * (x - at[k][0]) + (y - at[k][1]) * (y - at[k][1]));
          var gap = r[k] - Math.sqrt(d2[k]);
          if (gap > best) { best = gap; near = k; }
          if (gap > 0) front = Math.max(front, at[k][2] + Math.sqrt(r[k] * r[k] - d2[k]));
        }
        if (front < -1e8) front = at[near][2];
        var sum = 0;
        for (k = 0; k < n; k++) sum += mol.atoms[k][4] / Math.sqrt(d2[k] + (front - at[k][2]) * (front - at[k][2]));
        inside[j * nx + i] = best;
        pot[j * nx + i] = sum;
      }
    }
    return { at: at, nx: nx, half: half, inside: inside, pot: pot };
  }

  // The part of the visible skin that is red, from the first step of colour on, in per cent.
  function share(mol, v) {
    var s = skin(mol, v), all = 0, red = 0;
    for (var k = 0; k < s.inside.length; k++) {
      if (s.inside[k] <= 0) continue;
      all++;
      if (s.pot[k] < -STEPS[0]) red++;
    }
    return 100 * red / all;
  }

  // The places with f > 0 as a path to fill, and their edge.
  function region(s, f, cx, cy, t) {
    var nx = s.nx, fill = "", edge = "", run = -1;
    function P(u, w) { return t.f2(cx + SCALE * (u * STEP - s.half)) + " " + t.f2(cy - SCALE * (w * STEP - s.half)); }
    for (var q = 0; q < nx - 1; q++) {
      for (var p = 0; p < nx; p++) {
        var c = p < nx - 1 ? [f(q * nx + p), f(q * nx + p + 1), f((q + 1) * nx + p + 1), f((q + 1) * nx + p)] : [-1, -1, -1, -1];
        var plus = c.filter(function (z) { return z > 0; }).length;
        if (plus === 4) { if (run < 0) run = p; continue; }
        if (run >= 0) { fill += "M" + P(run, q) + "L" + P(p, q) + "L" + P(p, q + 1) + "L" + P(run, q + 1) + "Z"; run = -1; }
        if (plus === 0) continue;
        var C = [[p, q], [p + 1, q], [p + 1, q + 1], [p, q + 1]], ring = [], cuts = [];
        for (var k = 0; k < 4; k++) {
          var e = (k + 1) % 4;
          if (c[k] > 0) ring.push(P(C[k][0], C[k][1]));
          if ((c[k] > 0) !== (c[e] > 0)) {
            var w = c[k] / (c[k] - c[e]), g = P(C[k][0] + w * (C[e][0] - C[k][0]), C[k][1] + w * (C[e][1] - C[k][1]));
            ring.push(g);
            cuts.push(g);
          }
        }
        fill += "M" + ring.join("L") + "Z";
        for (var b = 0; b + 1 < cuts.length; b += 2) edge += "M" + cuts[b] + "L" + cuts[b + 1];
      }
    }
    return { fill: fill, edge: edge };
  }

  function layer(d, colour) { return d ? '<path d="' + d + '" fill="' + colour + '" stroke="' + colour + '" stroke-width="0.6"/>' : ""; }

  // The side that the reader sees: the direction to the eye, in the axes of the molecules (x from the far end to the near end, z out of the plane).
  function side(v) {
    var a = v.turn * Math.PI / 180, b = v.tilt * Math.PI / 180, x = -Math.sin(a) * Math.cos(b), z = Math.cos(a) * Math.cos(b);
    return Math.abs(z) > 0.8 ? "face" : x < -0.8 ? "far" : x > 0.8 ? "near" : "between";
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { propene: share(MOLECULES[0], v), propenal: share(MOLECULES[1], v), say: side(v) }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], cy = 112;
      MOLECULES.forEach(function (mol) {
        var s = skin(mol, v), rim = region(s, function (k) { return s.inside[k]; }, mol.x, cy, t);
        out.push(layer(rim.fill, "#F6F6F4"));
        [[-1, RED], [1, BLUE]].forEach(function (side) {
          STEPS.forEach(function (step, n) {
            out.push(layer(region(s, function (k) { return Math.min(side[0] * s.pot[k] - step, 0.4 * s.inside[k]); }, mol.x, cy, t).fill, side[1][n]));
          });
        });
        out.push('<path d="' + rim.edge + '" fill="none" stroke="#6B7280" stroke-width="1.1" stroke-linecap="round"/>');
        function at(k) { return [mol.x + SCALE * s.at[k][0], cy - SCALE * s.at[k][1]]; }
        mol.bonds.forEach(function (b) {
          var p = at(b[0]), q = at(b[1]);
          out.push('<path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + "L" + t.f2(q[0]) + " " + t.f2(q[1]) + '" fill="none" stroke="#1F2328" stroke-width="' + (b[2] === 2 ? 3 : 1.2) + '"/>');
        });
        mol.atoms.forEach(function (a, k) {
          var p = at(k);
          out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + (a[0] === "H" ? 1.6 : 2.6) + '" fill="' + (a[0] === "O" ? "#C30503" : "#1F2328") + '"/>');
        });
        out.push('<text class="lab" x="' + mol.x + '" y="226" text-anchor="middle" style="font-size:13px">' + mol.key + "</text>");
      });
      var strip = RED.slice().reverse().concat(["#F6F6F4"], BLUE);
      strip.forEach(function (c, k) { out.push('<rect x="' + (133 + 14 * k) + '" y="242" width="14" height="9" fill="' + c + '"/>'); });
      out.push('<text class="lab" x="126" y="251" text-anchor="end" style="font-size:12px">' + (t.lang === "vi" ? "giàu −" : "rich −") + "</text>");
      out.push('<text class="lab" x="294" y="251" text-anchor="start" style="font-size:12px">' + (t.lang === "vi" ? "+ nghèo" : "+ poor") + "</text>");
      return out.join("");
    },
  };
})());
