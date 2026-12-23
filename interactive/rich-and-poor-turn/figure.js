/* O1, chapter 3: chloromethane, methanol and ethene with the calculated charge on their skin. The charges and the places are those of
   data/O1/charges-o1, and each molecule begins as in the upper row of figs/O1/o1-03-rich-and-poor-turn.py. The same model as chargemap in
   figs/O1/_o1_charge.py: point charges at the nuclei, a skin at 1.2 times the radius of each atom, and the steps 0.02, 0.05, 0.10, 0.16 and
   0.24 e/angstrom on both sides. */
chbFigure("rich-and-poor-turn", (function () {
  var S = chbSpace, W = 420, H = 210, SCALE = 20, STEP = 0.1, SKIN = 1.2;
  var RADIUS = { H: 1.10, C: 1.70, O: 1.52, Cl: 1.75 }, STEPS = [0.02, 0.05, 0.10, 0.16, 0.24];
  var RED = ["#F6DEE4", "#ECBAC6", "#E297A9", "#D9738C", "#CF506F"], BLUE = ["#DFE6FA", "#BDCCF4", "#9CB1EE", "#7A97E8", "#587CE2"];
  // symbol, x, y, z in angstroms, charge in e
  var MOLECULES = [
    { key: "chloromethane", x: 76, bonds: [[0, 1], [0, 2], [0, 3], [0, 4]],
      atoms: [["C", 0, -0.7229, 0.2589, -0.379], ["Cl", 0, 1.0625, 0.2589, -0.136], ["H", 0, -1.0625, -0.7768, 0.171],
        ["H", 0.8969, -1.0625, 0.7768, 0.172], ["H", -0.8969, -1.0625, 0.7768, 0.172]] },
    { key: "methanol", x: 212, bonds: [[0, 1], [0, 2], [0, 3], [0, 4], [1, 5]],
      atoms: [["C", 0.6815, 0.0628, 0, 0.104], ["O", -0.7455, 0.0628, 0, -0.596], ["H", 1.0547, -0.9676, 0, 0.08],
        ["H", 1.0547, 0.5781, -0.8924, 0.012], ["H", 1.0547, 0.5781, 0.8924, 0.012], ["H", -1.0547, 0.9676, 0, 0.388]] },
    { key: "ethene", x: 346, bonds: [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5]],
      atoms: [["C", 0.6695, 0, 0, -0.335], ["C", -0.6695, 0, 0, -0.335], ["H", 1.2321, -0.9289, 0, 0.168],
        ["H", 1.2321, 0.9289, 0, 0.167], ["H", -1.2321, -0.9289, 0, 0.168], ["H", -1.2321, 0.9289, 0, 0.167]] }];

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

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var out = {};
      MOLECULES.forEach(function (m) { out[m.key] = shares(m, v).red; });
      out.say = out.chloromethane < 8 ? "carbon" : out.chloromethane > 80 ? "chlorine" : out.methanol < 1 ? "hidden" : "both";
      return out;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], cy = 82;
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
          out.push('<path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + "L" + t.f2(q[0]) + " " + t.f2(q[1]) + '" fill="none" stroke="#1F2328" stroke-width="1.1"/>');
        });
        mol.atoms.forEach(function (a, k) {
          var p = at(k);
          out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + (a[0] === "H" ? 1.6 : 2.6) + '" fill="' + (a[0] === "O" ? "#C30503" : a[0] === "Cl" ? "#1E7D1E" : "#1F2328") + '"/>');
        });
        out.push('<text class="lab" x="' + mol.x + '" y="170" text-anchor="middle" style="font-size:13px">' + mol.key + "</text>");
      });
      var strip = RED.slice().reverse().concat(["#F6F6F4"], BLUE);
      strip.forEach(function (c, k) { out.push('<rect x="' + (133 + 14 * k) + '" y="188" width="14" height="9" fill="' + c + '"/>'); });
      out.push('<text class="lab" x="126" y="197" text-anchor="end" style="font-size:12px">' + (t.lang === "vi" ? "giàu −" : "rich −") + "</text>");
      out.push('<text class="lab" x="294" y="197" text-anchor="start" style="font-size:12px">' + (t.lang === "vi" ? "+ nghèo" : "+ poor") + "</text>");
      return out.join("");
    },
  };
})());
