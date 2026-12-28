/* M2, chapter 3: the face-centred cube on its corner, built from below. The atoms lie at four heights, 1, 6, 6 and 1 of them, in the layers A, B, C and A.
   The still picture is figs/M2/m2-03-cubes.py (m2-03-cube-in-the-stack). One unit is the edge of the cube. */
chbFigure("cube-in-the-stack", (function () {
  var S = chbSpace, W = 440, H = 290, INK = "#1F2328";
  var FILL = ["#93BABA", "#E5C28C", "#BD9FEE", "#93BABA"], LINE = ["#0F6868", "#C77700", "#6D28D9", "#0F6868"];
  // The long diagonal of the cube points up. x to the right, y up, z towards the reader.
  function place(p) { var q = [p[0] - 0.5, p[1] - 0.5, p[2] - 0.5]; return [(q[0] - q[1]) / Math.sqrt(2), (q[0] + q[1] + q[2]) / Math.sqrt(3), (2 * q[2] - q[0] - q[1]) / Math.sqrt(6)]; }
  var atoms = [], corners = [], i, j, k;
  for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) for (k = 0; k < 3; k++) if ((i + j + k) % 2 === 0) atoms.push({ p: [i / 2, j / 2, k / 2], h: (i + j + k) / 2 });
  for (i = 0; i < 8; i++) corners.push([i & 1, (i >> 1) & 1, i >> 2]);
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { atoms: atoms.filter(function (a) { return a.h < v.heights; }).length, say: "h" + v.heights }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", all = [], o = { turn: v.turn, tilt: v.tilt, cx: 165, cy: H / 2, scale: 138 };
      function at(p) { return S.place(place(p), o, true); }
      for (i = 0; i < 8; i++) for (j = i + 1; j < 8; j++) if ([1, 2, 4].indexOf(i ^ j) >= 0) {
        for (k = 0; k < 6; k++) {
          var p = at(corners[i].map(function (a, n) { return a + (corners[j][n] - a) * k / 6; })), q = at(corners[i].map(function (a, n) { return a + (corners[j][n] - a) * (k + 1) / 6; }));
          all.push({ z: (p.z + q.z) / 2, svg: '<line stroke="currentColor" stroke-opacity="0.6" x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
        }
      }
      [1, 2].forEach(function (h) {
        if (v.heights <= h) return;
        var tri = corners.filter(function (c) { return c[0] + c[1] + c[2] === h; }).map(at);
        all.push({ z: (tri[0].z + tri[1].z + tri[2].z) / 3, svg: '<polygon points="' + tri.map(function (p) { return t.f2(p.x) + "," + t.f2(p.y); }).join(" ") + '" fill="' + FILL[h] + '" fill-opacity="0.45" stroke="' + LINE[h] + '" stroke-width="1.5"/>' });
      });
      atoms.forEach(function (a) {
        if (a.h >= v.heights) return;
        var p = at(a.p);
        all.push({ z: p.z + 0.09, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="10" fill="' + FILL[a.h] + '" stroke="' + INK + '"/>' });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all), count = [1, 6, 6, 1];
      for (i = 0; i < v.heights; i++) {
        out += '<circle cx="332" cy="' + (200 - 30 * i) + '" r="8" fill="' + FILL[i] + '" stroke="' + INK + '"/>';
        out += '<text class="lab" x="349" y="' + (205 - 30 * i) + '">' + "ABCA"[i] + ": " + count[i] + (vi ? " nguyên tử" : count[i] === 1 ? " atom" : " atoms") + "</text>";
      }
      return out;
    },
  };
})());
