/* O2, chapter 1: the charge map of methanal, which the reader turns. The still twin is figs/O2/o2-01-methanal-map-turn.py. The model is that of
   figs/O2/_o2_charge.py: point charges at the nuclei, a skin at 1.2 times the radius of each atom, and the steps 0.02, 0.05, 0.10, 0.16 and
   0.24 e/angstrom on both sides. The charge comes from the dipole moment 2.33 D and the length 1.205 angstroms of C=O. */
chbFigure("methanal-map-turn", (function () {
  var S = chbSpace, W = 420, H = 250, SCALE = 40, STEP = 0.1, SKIN = 1.2;
  var RADIUS = { H: 1.10, C: 1.70, O: 1.52 }, STEPS = [0.02, 0.05, 0.10, 0.16, 0.24];
  var RED = ["#F6DEE4", "#ECBAC6", "#E297A9", "#D9738C", "#CF506F"], BLUE = ["#DFE6FA", "#BDCCF4", "#9CB1EE", "#7A97E8", "#587CE2"];
  // symbol, x, y, z in angstroms, charge in e; the plane of the molecule lies flat, and y goes up
  var Q = 2.33 / (4.80 * 1.205);
  var MOL = { bonds: [[0, 1], [0, 2], [0, 3]], atoms: [["C", 0, 0, 0, Q], ["O", 1.205, 0, 0, -Q], ["H", -0.588, 0, -0.943, 0], ["H", -0.588, 0, 0.943, 0]] };

  // On a grid round the molecule: how far inside the outline each point is, and the potential on the front of the skin there.
  function skin(mol, v) {
    var at = mol.atoms.map(function (a) { return S.view([a[1], a[2], a[3]], v.turn, v.tilt); });
    var r = mol.atoms.map(function (a) { return SKIN * RADIUS[a[0]]; }), n = at.length, half = 4.2, nx = Math.round(2 * half / STEP) + 1;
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

  // The parts of the visible skin that are red and blue, from the first step of colour on, in per cent.
  function shares(mol, v) {
    var s = skin(mol, v), all = 0, red = 0, blue = 0;
    for (var k = 0; k < s.inside.length; k++) {
      if (s.inside[k] <= 0) continue;
      all++;
      if (s.pot[k] < -STEPS[0]) red++;
      if (s.pot[k] > STEPS[0]) blue++;
    }
    return { red: 100 * red / all, blue: 100 * blue / all };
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

  // Which side of the molecule the reader sees: the direction to the eye, in the axes of the molecule.
  function side(v) {
    var a = v.turn * Math.PI / 180, b = v.tilt * Math.PI / 180, x = -Math.sin(a) * Math.cos(b), y = Math.sin(b);
    return Math.abs(y) > 0.8 ? "above" : x > 0.8 ? "oxygen" : x < -0.8 ? "hydrogen" : Math.abs(y) < 0.3 ? "edge" : "between";
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { var s = shares(MOL, v); return { blue: s.blue, red: s.red, say: side(v) }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], cx = 200, cy = 108;
      var s = skin(MOL, v), rim = region(s, function (k) { return s.inside[k]; }, cx, cy, t);
      out.push(layer(rim.fill, "#F6F6F4"));
      [[-1, RED], [1, BLUE]].forEach(function (one) {
        STEPS.forEach(function (step, n) {
          out.push(layer(region(s, function (k) { return Math.min(one[0] * s.pot[k] - step, 0.4 * s.inside[k]); }, cx, cy, t).fill, one[1][n]));
        });
      });
      out.push('<path d="' + rim.edge + '" fill="none" stroke="#6B7280" stroke-width="1.1" stroke-linecap="round"/>');
      function at(k) { return [cx + SCALE * s.at[k][0], cy - SCALE * s.at[k][1]]; }
      MOL.bonds.forEach(function (b) {
        var p = at(b[0]), q = at(b[1]);
        out.push('<path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + "L" + t.f2(q[0]) + " " + t.f2(q[1]) + '" fill="none" stroke="#1F2328" stroke-width="1.6"/>');
      });
      MOL.atoms.map(function (a, k) { return [a, at(k), s.at[k][2]]; }).sort(function (a, b) { return a[2] - b[2]; }).forEach(function (a) {
        var p = a[1], letter = a[0][0];
        out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="9" fill="#FFFFFF" stroke="#1F2328" stroke-width="0.8"/>');
        out.push('<text x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 4.3) + '" text-anchor="middle" fill="' + (letter === "O" ? "#C30503" : "#1F2328") + '" style="font-size:12px">' + letter + "</text>");
      });
      var strip = RED.slice().reverse().concat(["#F6F6F4"], BLUE);
      strip.forEach(function (c, k) { out.push('<rect x="' + (133 + 14 * k) + '" y="228" width="14" height="9" fill="' + c + '"/>'); });
      out.push('<text class="lab" x="126" y="237" text-anchor="end" style="font-size:12px">' + (t.lang === "vi" ? "giàu \u2212" : "rich \u2212") + "</text>");
      out.push('<text class="lab" x="294" y="237" text-anchor="start" style="font-size:12px">' + (t.lang === "vi" ? "+ nghèo" : "+ poor") + "</text>");
      return out.join("");
    },
  };
})());
