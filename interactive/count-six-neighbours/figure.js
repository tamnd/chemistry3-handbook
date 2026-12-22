/* P1, chapter 9: one ion of the salt crystal and the 26 ions around it. The reader turns the block and lights the shells of
   neighbours one after the other. The distance of neighbours is half the cell edge, 564.02 pm; the sizes are signs. */
chbFigure("count-six-neighbours", (function () {
  var S = chbSpace, W = 420, H = 270, NEAR = 564.02 / 2;
  var IONS = { 1: ["Na⁺", "#B190FE", 0.27], "-1": ["Cl⁻", "#5DB77D", 0.36] }, PULL = "#1D4ED8", PUSH = "#B3471B";
  var PLACES = [];
  [-1, 0, 1].forEach(function (x) { [-1, 0, 1].forEach(function (y) { [-1, 0, 1].forEach(function (z) {
    PLACES.push([x, y, z]);
  }); }); });
  function far(p) { return p[0] * p[0] + p[1] * p[1] + p[2] * p[2]; }
  function line(a, b, more) {
    return '<line x1="' + a.x.toFixed(1) + '" y1="' + a.y.toFixed(1) + '" x2="' + b.x.toFixed(1) + '" y2="' + b.y.toFixed(1) + '" ' + more + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = 0, sum = 0;
      PLACES.forEach(function (p) {
        var q = far(p);
        if (!q || q > v.shell) return;
        if (q === v.shell) n++;
        sum += (q % 2 ? 1 : -1) / Math.sqrt(q);
      });
      return { n: n, r: NEAR * Math.sqrt(v.shell), sum: sum, say: ["none", "six", "twelve", "eight"][v.shell] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 76 }, parts = [];
      PLACES.forEach(function (p, i) {
        PLACES.forEach(function (q, j) {
          if (j > i && far([p[0] - q[0], p[1] - q[1], p[2] - q[2]]) === 1) {
            var a = S.place(p, o), b = S.place(q, o);
            parts.push({ z: -99, svg: line(a, b, 'class="grid"') });
          }
        });
      });
      PLACES.forEach(function (p) {
        var q = far(p), sign = (v.ion ? -1 : 1) * (q % 2 ? -1 : 1), a = S.place(p, o), look = IONS[sign];
        var r = o.scale * a.f * look[2], lit = !q || q === v.shell;
        if (q && lit) {
          var e = IONS[v.ion ? -1 : 1][2] / Math.sqrt(q);
          var c = S.place([e * p[0], e * p[1], e * p[2]], o), k = Math.hypot(a.x - c.x, a.y - c.y), u = k ? r / k : 0;
          if (k > r) parts.push({ z: a.z / 2, svg: line(c, { x: a.x - u * (a.x - c.x), y: a.y - u * (a.y - c.y) },
            'stroke-width="2.4" stroke="' + (q % 2 ? PULL : PUSH) + '"') });
        }
        parts.push({ z: a.z, svg: '<g opacity="' + (lit ? 1 : 0.28) + '"><circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) +
          '" fill="' + look[1] + '" stroke="#1a1a1a" stroke-width="' + (q ? 0.8 : 2.2) + '"/>' +
          (lit ? '<text class="lab" style="fill:#1a1a1a" x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 4) + '" text-anchor="middle">' + look[0] + "</text>" : "") + "</g>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
