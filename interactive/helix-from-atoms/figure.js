/* B1, chapter 4: the helix of ubiquitin, residues 23 to 34 (1UBQ), as atoms of the backbone and as a ribbon, in Å, with the axis up and the amino end below. Each
   residue has five atoms in the order N, CA, C, O, H; the H are computed. See figure.yaml. */
chbFigure("helix-from-atoms", (function () {
  var S = chbSpace, W = 440, H = 400, COL = { C: "#43474D", N: "#0353C9", O: "#C30503", H: "#FFFFFF" };
  var ATOMS = (
    "N -1.03 -8.60 -0.05; C -1.67 -7.62 0.83; C -0.64 -6.60 1.31; O -0.93 -5.40 1.46; H -1.03 -9.58 0.22; N 0.57 -7.05 1.56; " +
    "C 1.66 -6.11 1.97; C 1.87 -5.04 0.92; O 2.12 -3.85 1.24; H 0.76 -8.04 1.48; N 1.81 -5.43 -0.34; C 1.99 -4.54 -1.50; " +
    "C 0.87 -3.50 -1.58; O 1.12 -2.31 -1.84; H 1.62 -6.41 -0.53; N -0.34 -4.00 -1.39; C -1.51 -3.13 -1.41; " +
    "C -1.35 -2.04 -0.35; O -1.57 -0.86 -0.61; H -0.46 -4.99 -1.22; N -0.95 -2.46 0.85; C -0.77 -1.51 1.95; C 0.29 -0.48 1.61; " +
    "O 0.15 0.70 2.01; H -0.78 -3.44 1.00; N 1.35 -0.88 0.93; C 2.39 0.05 0.48; C 1.86 1.03 -0.55; O 2.21 2.25 -0.53; " +
    "H 1.44 -1.86 0.70; N 0.99 0.59 -1.45; C 0.37 1.51 -2.43; C -0.52 2.55 -1.72; O -0.56 3.76 -2.06; H 0.75 -0.39 -1.48; " +
    "N -1.20 2.10 -0.66; C -2.08 3.02 0.08; C -1.16 4.00 0.82; O -1.51 5.19 0.96; H -1.12 1.13 -0.38; N -0.06 3.54 1.36; " +
    "C 0.84 4.51 2.07; C 1.34 5.56 1.06; O 1.36 6.80 1.26; H 0.18 2.56 1.29; N 1.80 5.05 -0.05; C 2.31 5.93 -1.13; " +
    "C 1.28 6.97 -1.52; O 1.58 8.17 -1.78; H 1.82 4.05 -0.17; N 0.00 6.58 -1.62; C -0.97 7.60 -2.10; C -1.69 8.39 -1.07; " +
    "O -2.03 9.58 -1.39; H -0.29 5.64 -1.38; N -1.87 7.97 0.15; C -2.56 8.70 1.19; C -1.73 8.91 2.43; O -2.20 9.57 3.37; " +
    "H -1.51 7.06 0.39"
  ).split("; ").map(function (a) { a = a.split(" "); return [a[0], [+a[1], +a[2], +a[3]]]; });
  // the two edges of the ribbon, five steps for each residue
  var BAND = (
    "-1.19 -8.73 0.81 -2.14 -6.52 0.85; -0.57 -8.45 1.30 -1.34 -6.20 0.96; 0.10 -8.13 1.84 -0.48 -5.90 1.17; " +
    "0.84 -7.79 2.30 0.25 -5.65 1.39; 1.68 -7.41 2.50 0.70 -5.42 1.57; 2.35 -7.08 1.85 0.97 -5.13 2.08; " +
    "2.25 -6.88 1.07 1.71 -4.71 1.95; 2.41 -6.59 0.35 1.97 -4.36 1.13; 2.56 -6.25 -0.55 1.99 -4.07 0.26; " +
    "2.50 -5.88 -1.49 1.94 -3.81 -0.42; 1.83 -5.56 -2.10 2.15 -3.52 -0.89; 1.05 -5.36 -1.95 1.88 -3.14 -1.57; " +
    "0.30 -5.11 -2.01 1.02 -2.84 -1.74; -0.62 -4.82 -2.04 0.15 -2.58 -1.66; -1.56 -4.48 -1.87 -0.49 -2.36 -1.52; " +
    "-2.12 -4.13 -1.16 -0.90 -2.13 -1.66; -1.88 -3.89 -0.38 -1.47 -1.74 -1.36; -1.79 -3.60 0.38 -1.49 -1.39 -0.52; " +
    "-1.62 -3.24 1.29 -1.27 -1.09 0.30; -1.23 -2.85 2.17 -1.05 -0.82 0.91; -0.34 -2.51 2.47 -1.20 -0.52 1.43; " +
    "0.30 -2.28 1.98 -0.72 -0.11 2.01; 1.01 -2.00 1.78 0.13 0.24 1.79; 1.88 -1.65 1.48 0.89 0.52 1.34; " +
    "2.68 -1.28 0.95 1.42 0.77 0.94; 2.86 -0.95 0.02 1.92 1.05 0.94; 2.25 -0.75 -0.56 2.39 1.45 0.38; " +
    "1.91 -0.49 -1.24 2.04 1.77 -0.44; 1.45 -0.17 -2.06 1.46 2.03 -1.12; 0.79 0.18 -2.77 0.98 2.26 -1.58; " +
    "-0.16 0.51 -2.82 0.89 2.52 -2.04; -0.65 0.72 -2.13 0.29 2.90 -2.40; -1.26 0.99 -1.67 -0.42 3.23 -1.91; " +
    "-1.97 1.33 -1.06 -0.96 3.50 -1.23; -2.53 1.70 -0.28 -1.32 3.73 -0.67; -2.39 2.02 0.68 -1.77 4.01 -0.51; " +
    "-1.59 2.22 1.03 -2.04 4.41 0.16; -1.01 2.49 1.53 -1.44 4.74 0.80; -0.29 2.82 2.11 -0.67 5.02 1.23; " +
    "0.57 3.18 2.54 -0.04 5.25 1.48; 1.47 3.52 2.34 0.22 5.49 1.80; 1.78 3.71 1.55 0.82 5.88 1.89; " +
    "2.15 3.95 0.85 1.37 6.19 1.25; 2.55 4.25 0.00 1.71 6.45 0.47; 2.78 4.58 -0.94 1.90 6.68 -0.16; " +
    "2.38 4.93 -1.80 2.23 6.93 -0.47; 1.54 5.20 -1.95 2.31 7.31 -1.12; 0.86 5.51 -2.20 1.65 7.70 -1.57; " +
    "0.05 5.87 -2.46 0.84 8.04 -1.80; -0.83 6.24 -2.53 0.13 8.35 -1.91; -1.51 6.53 -2.04 -0.43 8.66 -2.16; " +
    "-1.57 6.74 -1.31 -1.23 8.97 -2.13; -1.82 6.92 -0.77 -1.64 9.23 -1.42; -2.39 7.16 -0.17 -1.63 9.41 -0.50; " +
    "-3.17 7.70 0.35 -1.37 9.28 0.58; -3.66 8.36 0.85 -1.46 9.03 1.53"
  ).split("; ").map(function (a) { a = a.split(" ").map(Number); return [a.slice(0, 3), a.slice(3)]; });
  var N = ATOMS.length / 5, BONDS = [], HOLDS = [], i;
  for (i = 0; i < N; i++) {
    BONDS.push([5 * i, 5 * i + 1, 1], [5 * i + 1, 5 * i + 2, 1], [5 * i + 2, 5 * i + 3, 2], [5 * i, 5 * i + 4, 1]);
    if (i) BONDS.push([5 * i - 3, 5 * i, 1]);
    if (i + 4 < N) HOLDS.push([5 * i + 3, 5 * (i + 4) + 4]);
  }
  function size(e) { return e === "H" ? 0.25 : 0.37; }
  function far(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var sum = HOLDS.reduce(function (s, h) { return s + far(ATOMS[h[0]][1], ATOMS[h[1] - 4][1]); }, 0);
      return { bonds: HOLDS.length, mean: sum / HOLDS.length, say: v.show === 1 ? "atoms" : "ribbon" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 17 }, parts = [], vi = t.lang === "vi", ends;
      function on(p) { return S.place(p, o, true); }
      if (v.show === 1) {
        ATOMS.forEach(function (a) {
          var p = on(a[1]);
          parts.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(o.scale * size(a[0])) + '" fill="' + COL[a[0]] +
            '" stroke="#1F2328" stroke-width="0.8"/>' });
        });
        BONDS.forEach(function (b) {
          var p = on(ATOMS[b[0]][1]), q = on(ATOMS[b[1]][1]), n = Math.hypot(q.x - p.x, q.y - p.y) || 1, k, s;
          for (k = 0; k < b[2]; k++) {
            s = (2 * k - b[2] + 1) * 1.6 / n;
            parts.push({ z: (p.z + q.z) / 2 - 0.3, svg: S.line([p.x - s * (q.y - p.y), p.y + s * (q.x - p.x)], [q.x - s * (q.y - p.y), q.y + s * (q.x - p.x)],
              "stick", t.f2) });
          }
        });
        HOLDS.forEach(function (b) {
          var p = on(ATOMS[b[0]][1]), q = on(ATOMS[b[1]][1]);
          parts.push({ z: (p.z + q.z) / 2, svg: '<line stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0.1 5" x1="' + t.f2(p.x) +
            '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
        });
      } else {
        BAND.slice(1).forEach(function (b, k) {
          var a = BAND[k], p = [a[0], b[0], b[1], a[1]].map(on);
          var ux = p[1].x - p[0].x, uy = p[1].y - p[0].y, uz = o.scale * (p[1].z - p[0].z), wx = p[3].x - p[0].x, wy = p[3].y - p[0].y, wz = o.scale * (p[3].z - p[0].z);
          var nz = ux * wy - uy * wx, full = Math.hypot(uy * wz - uz * wy, uz * wx - ux * wz, nz) || 1, light = Math.abs(nz) / full;
          var ink = nz < 0 ? "#8B5CF6" : "#C4B5FD";
          parts.push({ z: (p[0].z + p[1].z + p[2].z + p[3].z) / 4, svg: '<polygon fill="' + ink + '" stroke="' + ink + '" stroke-width="0.6" points="' +
            p.map(function (r) { return t.f2(r.x) + "," + t.f2(r.y); }).join(" ") + '"/><polygon fill="#2E1065" fill-opacity="' + t.f2(0.45 * (1 - light)) + '" points="' +
            p.map(function (r) { return t.f2(r.x) + "," + t.f2(r.y); }).join(" ") + '"/>' + S.line([p[0].x, p[0].y], [p[1].x, p[1].y], "stick", t.f2) +
            S.line([p[3].x, p[3].y], [p[2].x, p[2].y], "stick", t.f2) });
        });
      }
      ends = [[ATOMS[1][1], vi ? "đầu amino, 23" : "amino end, 23"], [ATOMS[5 * N - 4][1], vi ? "đầu acid, 34" : "acid end, 34"]].map(function (e) {
        var p = on(e[0]);
        return '<text class="lab" x="' + t.f2(p.x < W / 2 ? 12 : W - 12) + '" y="' + t.f2(Math.max(18, Math.min(H - 8, p.y))) + '" text-anchor="' +
          (p.x < W / 2 ? "start" : "end") + '">' + e[1] + "</text>";
      }).join("");
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) + ends;
    }
  };
})());
