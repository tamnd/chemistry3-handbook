/* F5, chapter 12: the unit cell of ice with its four oxygen atoms, to turn, and the density for the number of molecules that the reader
   counts. Lengths in angstroms, after Goto, Hondoh and Mae (1990), entry 1538173 of the Crystallography Open Database. The still twin is
   figs/F5/f5-12-crystal.py. */
chbFigure("cell-of-ice", (function () {
  var S = chbSpace, W = 440, H = 290, A = 4.506, C = 7.346, VOLUME = 129.171, WATER = 18.015, AVOGADRO = 0.602214076, EDGES = [];
  var OXYGENS = [[1 / 3, 2 / 3, 0.0618], [2 / 3, 1 / 3, 0.5618], [2 / 3, 1 / 3, 0.9382], [1 / 3, 2 / 3, 0.4382]];
  function place(p) { return [A * (p[0] - p[1] / 2), C * p[2], -A * p[1] * Math.sqrt(3) / 2]; }
  var MIDDLE = place([0.5, 0.5, 0.5]), CORNERS = [], i, j, k;
  for (i = 0; i < 2; i++) for (j = 0; j < 2; j++) for (k = 0; k < 2; k++) CORNERS.push([i, j, k]);
  CORNERS.forEach(function (p, a) {
    CORNERS.slice(a + 1).forEach(function (q) {
      if (Math.abs(p[0] - q[0]) + Math.abs(p[1] - q[1]) + Math.abs(p[2] - q[2]) === 1) EDGES.push([p, q]);
    });
  });

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { density: v.n * WATER / (AVOGADRO * VOLUME), say: v.n < 4 ? "light" : v.n === 4 ? "ice" : "heavy" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 128, cy: H / 2, scale: 26 }, all = [], vi = t.lang === "vi";
      function at(p) { var q = place(p); return S.place([q[0] - MIDDLE[0], q[1] - MIDDLE[1], q[2] - MIDDLE[2]], o, true); }
      var far = CORNERS.reduce(function (a, b) { return at(b).z < at(a).z ? b : a; });
      EDGES.forEach(function (e) {
        var hid = e.indexOf(far) >= 0, p = at(e[0]), q = at(e[1]);
        all.push({ z: hid ? -99 : -97, svg: '<line stroke="currentColor" stroke-width="' + (hid ? 1 : 1.6) + '"' + (hid ? ' stroke-dasharray="4 4"' : "") + ' x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
      });
      OXYGENS.forEach(function (p) {
        var q = at(p), foot = at([p[0], p[1], 0]);
        all.push({ z: -98, svg: '<line class="grid" stroke-dasharray="2 4" x1="' + t.f2(foot.x) + '" y1="' + t.f2(foot.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="11" fill="#C30503" stroke="currentColor" stroke-width="0.9"/><text x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 4.5) + '" font-size="13" text-anchor="middle" fill="#FFFFFF">O</text>' });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      var n = v.n, words = vi ? ["a = b = 4,506 Å", "c = 7,346 Å", "góc ở đáy 120°", "", "nếu trong hộp có " + n, "phân tử nước thì", "khối lượng riêng là", t.num(m.density, 3) + " g/cm³"] :
        ["a = b = 4.506 Å", "c = 7.346 Å", "angle of the base 120°", "", "with " + n + (n === 1 ? " molecule" : " molecules"), "of water in the box", "the density is", t.num(m.density, 3) + " g/cm³"];
      words.forEach(function (w, i) { if (w) out += '<text class="lab" x="262" y="' + (62 + 23 * i) + '">' + w + "</text>"; });
      return out;
    },
  };
})());
