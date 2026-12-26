/* B1, chapter 7: three units of sugar in the pocket of lysozyme, to turn, and what holds them. See figure.yaml. */
chbFigure("pocket-of-lysozyme", (function () {
  var S = chbSpace, W = 420, H = 372, SCALE = 14.2;
  var POLAR = "#4D7C0F", PROTEIN = "#0F6868", OILY = "#B45309", MINUS = "#BE123C", QUIET = "#6B7280", DOTS = "#0F6868";
  // the places of the atoms in 1HEW in ångström, moved so that the middle of the picture is at 0, 0, 0
  var PLACES = {
    "S1": "C1 3.3 0.57 -0.83; C2 2.16 -0.37 -0.36; C3 1.36 0.32 0.73; C4 2.35 0.88 1.81; C5 3.62 1.56 1.3; C6 4.65 1.8 2.38; C7 0.94 -2 -1.8; " +
      "C8 0.05 -2.11 -2.98; N2 1.32 -0.73 -1.51; O1 4 -0.18 -1.82; O3 0.46 -0.57 1.41; O4 1.51 1.9 2.65; O5 4.25 0.66 0.31; O6 5.25 0.52 2.91; " +
      "O7 1.31 -2.88 -1.17",
    "S2": "C1 1.19 1.76 4.09; C2 1.11 3.25 4.76; C3 0.81 3.09 6.29; C4 -0.47 2.18 6.32; C5 -0.21 0.74 5.65; C6 -1.4 -0.15 5.87; " +
      "C7 2.43 5.33 4.33; C8 3.81 5.9 4.33; N2 2.36 4 4.61; O3 0.59 4.39 6.85; O4 -0.97 1.9 7.66; O5 -0.08 1.02 4.2; O6 -2.54 0.44 5.08; " +
      "O7 1.49 5.95 4.1",
    "S3": "C1 -2.14 2.23 8.46; C2 -2.1 1.85 9.94; C3 -3.45 2.07 10.55; C4 -4.06 3.44 10.14; C5 -3.9 3.79 8.64; C6 -4.2 5.26 8.38; " +
      "C7 -0.62 -0.11 10.55; C8 -0.64 -1.58 10.81; N2 -1.72 0.36 9.94; O3 -3.29 2.07 11.99; O4 -5.5 3.43 10.41; O5 -2.54 3.6 8.23; " +
      "O6 -3.38 5.82 7.31; O7 0.26 0.58 10.84",
    "Glu 35": "N 1.38 -0.38 -12.52; CA 2.08 -1.17 -11.51; C 2.81 -2.37 -12.06; O 3.98 -2.57 -11.68; CB 1.1 -1.66 -10.44; CG 0.65 -0.68 -9.36; " +
      "CD 1.69 -0.03 -8.5; OE1 2.86 -0.47 -8.39; OE2 1.29 1 -7.9",
    "Asp 52": "N 7.42 -6.39 -4; CA 6.05 -6.12 -4.5; C 5.68 -7.29 -5.43; O 6.53 -7.66 -6.25; CB 5.97 -4.75 -5.16; CG 6.4 -3.63 -4.22; " +
      "OD1 5.89 -3.5 -3.1; OD2 7.3 -2.87 -4.64",
    "Leu 56": "N -1.11 -6.24 -9; CA -1.32 -5.01 -8.21; C -0.13 -4.66 -7.35; O -0.24 -3.79 -6.47; CB -2.66 -5.14 -7.48; CG -3.93 -4.85 -8.27; " +
      "CD1 -5.17 -5.27 -7.48; CD2 -4 -3.36 -8.59",
    "Gln 57": "N 0.98 -5.31 -7.63; CA 2.24 -5.08 -6.9; C 2.02 -4.85 -5.41; O 2.36 -3.78 -4.86; CB 3.01 -3.92 -7.56; CG 3.53 -4.25 -8.95; " +
      "CD 4.81 -5.06 -8.95; OE1 5.93 -4.56 -8.74; NE2 4.64 -6.36 -9.19",
    "Ile 58": "N 1.47 -5.86 -4.78; CA 1.17 -5.88 -3.31; C 2.47 -6.15 -2.55; O 3.24 -7.06 -2.88; CB -0.01 -6.84 -3.07; CG1 -1.32 -6.15 -3.61; " +
      "CG2 -0.19 -7.32 -1.61; CD1 -2.37 -7.17 -4.09",
    "Asn 59": "N 2.69 -5.34 -1.52; CA 3.88 -5.35 -0.68; C 3.93 -6.38 0.43; O 3 -6.55 1.21; CB 4.04 -3.91 -0.11; CG 5.43 -3.78 0.53; " +
      "OD1 5.53 -3.83 1.75; ND2 6.43 -3.63 -0.33",
    "Trp 62": "N 3.67 -5.61 4.46; CA 2.36 -5.45 5.04; C 1.28 -6.46 4.76; O 0.56 -6.82 5.71; CB 1.74 -4.08 4.52; CG 2.53 -2.9 4.92; " +
      "CD1 3.48 -2.24 4.19; CD2 2.45 -2.2 6.18; NE1 4 -1.19 4.9; CE2 3.38 -1.14 6.12; CE3 1.68 -2.37 7.32; CZ2 3.57 -0.26 7.18; " +
      "CZ3 1.85 -1.5 8.37; CH2 2.78 -0.46 8.31",
    "Trp 63": "N 1.15 -6.86 3.5; CA 0.07 -7.74 3.08; C 0.24 -9.19 2.85; O -0.8 -9.91 2.92; CB -0.52 -7.05 1.75; CG -0.66 -5.57 1.91; " +
      "CD1 0.09 -4.59 1.34; CD2 -1.62 -4.9 2.75; NE1 -0.34 -3.35 1.76; CE2 -1.39 -3.52 2.62; CE3 -2.64 -5.35 3.58; CZ2 -2.15 -2.57 3.29; " +
      "CZ3 -3.4 -4.41 4.25; CH2 -3.16 -3.05 4.12",
    "Asp 101": "N -8.21 0.51 4.08; CA -7.4 0.82 5.26; C -7.28 2.27 5.68; O -6.79 2.47 6.85; CB -5.96 0.22 5.1; CG -5.42 -0.28 6.44; " +
      "OD1 -6.25 -0.66 7.32; OD2 -4.19 -0.33 6.65",
    "Asn 103": "N -6.04 5.05 3.43; CA -5.36 5.96 2.45; C -5.94 5.69 1.06; O -5.44 6.22 0.06; CB -3.83 6.14 2.65; CG -3.31 6.26 4.09; " +
      "OD1 -3.47 5.41 4.94; ND2 -2.5 7.3 4.32",
    "Ala 107": "N -2.38 4.04 -1.66; CA -1.53 2.93 -1.29; C -0.75 2.42 -2.53; O 0.27 1.72 -2.37; CB -2.33 1.82 -0.64",
    "Trp 108": "N -1.22 2.77 -3.71; CA -0.6 2.39 -4.98; C 0.11 3.63 -5.55; O -0.52 4.52 -6.12; CB -1.56 1.79 -6.01; CG -1.95 0.38 -5.71; " +
      "CD1 -1.27 -0.76 -6.05; CD2 -3.12 -0.04 -4.99; NE1 -1.95 -1.87 -5.58; CE2 -3.08 -1.45 -4.93; CE3 -4.18 0.64 -4.41; CZ2 -4.08 -2.19 -4.3; " +
      "CZ3 -5.17 -0.1 -3.77; CH2 -5.12 -1.49 -3.73"
  };
  // for each step: the coloured amino acids, and the lines [atom of the protein, atom of the sugar]
  var STEPS = [
    { colours: { "Trp 62": POLAR, "Trp 63": POLAR, "Asn 59": PROTEIN, "Ala 107": PROTEIN },
      lines: [["Trp 62", "NE1", "O6"], ["Trp 63", "NE1", "O3"], ["Asn 59", "N", "O7"], ["Ala 107", "O", "N2"]] },
    { colours: { "Trp 108": OILY }, lines: [["Trp 108", "NE1", "C8"]] },
    { colours: { "Glu 35": MINUS, "Asp 52": MINUS }, lines: [["Glu 35", "OE2", "C8"], ["Asp 52", "OD1", "O1"]] }
  ];
  var LABEL = { "Trp 62": "CZ3", "Trp 63": "CZ3", "Asn 59": "CB", "Ala 107": "CB", "Trp 108": "CZ2", "Glu 35": "CB", "Asp 52": "CB" };
  var atoms = {}, bonds = [];

  Object.keys(PLACES).forEach(function (group) {
    atoms[group] = {};
    PLACES[group].split("; ").forEach(function (a) {
      var w = a.split(" ");
      atoms[group][w[0]] = w.slice(1).map(Number);
    });
  });
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  // two atoms closer than 1.95 Å are bonded: inside the sugar, and inside the protein
  (function () {
    var all = [], i, j;
    Object.keys(atoms).forEach(function (g) { Object.keys(atoms[g]).forEach(function (a) { all.push([g, a, g.charAt(0) === "S"]); }); });
    for (i = 0; i < all.length; i++) {
      for (j = i + 1; j < all.length; j++) {
        if (all[i][2] === all[j][2] && far(atoms[all[i][0]][all[i][1]], atoms[all[j][0]][all[j][1]]) < 1.95) bonds.push([all[i], all[j]]);
      }
    }
  })();
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var near = STEPS[v.step - 1].lines.reduce(function (d, l) { return Math.min(d, far(atoms[l[0]][l[1]], atoms.S1[l[2]])); }, 99);
      return { near: near, say: ["bonds", "wall", "scissors"][v.step - 1] };
    },
    draw: function (v, m, t) {
      var step = STEPS[v.step - 1], out = [], names = [], taken = [];
      function at(p) {
        var q = S.view(p, v.turn, v.tilt);
        return { x: W / 2 + SCALE * q[0], y: H / 2 - SCALE * q[1], z: q[2] };
      }
      // what is far from the reader is paler
      function pale(z) { return t.f2(Math.max(0.35, Math.min(1, 0.72 + z / 30))); }
      function line(a, b, width, how, dots) {
        return '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" style="stroke-linecap:round;stroke-width:' + width +
          ";stroke-opacity:" + (dots ? 1 : pale((a.z + b.z) / 2)) + ";" + how + (dots ? ";stroke-dasharray:0.1 5" : "") + '"/>';
      }
      function ball(p, r, fill) {
        return { z: p.z + 0.01, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + r + '" style="fill-opacity:' + pale(p.z) + ";stroke:none;" + fill + '"/>' };
      }
      bonds.forEach(function (b) {
        var p = at(atoms[b[0][0]][b[0][1]]), q = at(atoms[b[1][0]][b[1][1]]), sugar = b[0][2];
        var c = b[0][0] === b[1][0] ? step.colours[b[0][0]] : null;
        out.push({ z: (p.z + q.z) / 2, svg: sugar ? line(p, q, 4.2, "stroke:var(--ink, #1a1a1a)") : line(p, q, c ? 2.6 : 1.1, ink("stroke", c || QUIET)) });
      });
      Object.keys(atoms).forEach(function (g) {
        var sugar = g.charAt(0) === "S";
        if (!sugar && !step.colours[g]) return;
        Object.keys(atoms[g]).forEach(function (a) {
          var e = a.charAt(0);
          if (e !== "C") out.push(ball(at(atoms[g][a]), sugar ? 5 : 3.8, "fill:" + S.COLOURS[e][0]));
        });
      });
      if (v.step === 2) out.push(ball(at(atoms.S1.C8), 6.5, ink("fill", OILY)));
      step.lines.forEach(function (l) {
        var p = at(atoms[l[0]][l[1]]), q = at(atoms.S1[l[2]]);
        out.push({ z: 50, svg: line(p, q, 2.4, ink("stroke", DOTS), true) });
      });
      // a word near a point: the first free place, always inside the picture
      function word(p, text, colour) {
        var w = 6.4 * text.length, x = Math.max(6 + w / 2, Math.min(W - 6 - w / 2, p.x)), y0 = Math.max(16, Math.min(H - 8, p.y - 8)), k, y;
        for (k = 0; k < 24; k++) {
          y = y0 + (k % 2 ? 1 : -1) * 7 * Math.ceil(k / 2);
          if (y >= 14 && y <= H - 6 && !taken.some(function (b) { return Math.abs(b[0] - x) < (b[2] + w) / 2 + 2 && Math.abs(b[1] - y) < 13; })) break;
        }
        taken.push([x, y, w]);
        names.push('<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="' + (colour ? ink("fill", colour) : "") + '">' + text + "</text>");
      }
      Object.keys(step.colours).forEach(function (g) { word(at(atoms[g][LABEL[g]]), g, step.colours[g]); });
      if (v.step === 2) word(at(atoms.S1.C8), "CH₃", OILY);
      ["1", "2", "3"].forEach(function (n) {
        word(at(["C1", "C2", "C3", "C4", "C5", "O5"].reduce(function (s, a) { return s.map(function (x, k) { return x + atoms["S" + n][a][k] / 6; }); }, [0, 0, 0])), n);
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + names.join("");
    }
  };
})());
