/* P7, chapter 13: lithium between two sheets of graphite, to turn. In angstroms: 1.42 from carbon to carbon. The sheets stand 3.7 apart in the picture.
   The still twin is figs/P7/p7-13-lithium-between-sheets.py. */
chbFigure("lithium-between-sheets", (function () {
  var S = chbSpace, W = 440, H = 280, CC = 1.42, A = CC * Math.sqrt(3), GAP = 3.7;
  var LI = "#A78BFA", CARBON = "#57606B", LINE = "#1a1a1a", RINGS = [], BONDS = [];
  (function () {
    var seen = {}, i, j;
    for (i = -2; i <= 2; i++) for (j = -2; j <= 2; j++) if (Math.abs(i + j) <= 2) RINGS.push([A * (i + j / 2), A * j * Math.sqrt(3) / 2, (i - j) % 3 === 0]);
    RINGS.forEach(function (r) {
      function corner(k) { var a = Math.PI * (30 + 60 * k) / 180; return [r[0] + CC * Math.cos(a), r[1] + CC * Math.sin(a)]; }
      for (var k = 0; k < 6; k++) {
        var p = corner(k), q = corner(k + 1), name = ((p[0] + q[0]) / 2 + 100).toFixed(1) + " " + ((p[1] + q[1]) / 2 + 100).toFixed(1);
        if (!seen[name]) { seen[name] = 1; BONDS.push([p, q]); }
      }
    });
  })();
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var guests = RINGS.filter(function (r) { return r[2]; }).length;
      return { guests: guests, rings: RINGS.length, say: v.tilt >= 76 ? "above" : v.sheets === 1 ? "open" : "side" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 19 }, all = [];
      function at(x, y, z) { return S.place([x, z, -y], o, true); }
      for (var s = 0; s < v.sheets; s++) {
        BONDS.forEach(function (b) {
          var z = s ? GAP / 2 : -GAP / 2, p = at(b[0][0], b[0][1], z), q = at(b[1][0], b[1][1], z);
          all.push({ z: (p.z + q.z) / 2, svg: '<line style="stroke:' + CARBON + '" stroke-width="2.6" stroke-linecap="round" x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
        });
      }
      RINGS.forEach(function (r) {
        if (!r[2]) return;
        var p = at(r[0], r[1], 0);
        all.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="12" fill="' + LI + '" stroke="' + LINE + '" stroke-width="0.8"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
    },
  };
})());
