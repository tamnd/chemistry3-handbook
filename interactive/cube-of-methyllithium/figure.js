/* I3, chapter 9: one cube of methyllithium, with the three edges of one carbon atom marked. Lengths are in angstroms. See figure.yaml. */
chbFigure("cube-of-methyllithium", (function () {
  var S = chbSpace, W = 440, H = 330, SCALE = 52, R = 0.44, MARK = "#1D4ED8";
  var CARBON = [[-1.5486, -1.0509, -0.7967], [1.3811, -1.2551, 1.3531], [1.4063, 0.9268, -1.574], [-0.6564, 1.7746, 1.3172]];
  var LITHIUM = [[1.3316, 0.9037, 0.685], [0.7224, -1.0509, -0.7967], [-0.7094, 1.0589, -0.7967], [-0.709, -0.4815, 1.2347]];
  var HYDROGEN = [[0, -1.5241, -1.8959, -0.4522], [0, -1.4437, -1.0662, -1.703], [0, -2.3245, -0.6298, -0.5665], [1, 1.2482, -1.0982, 2.2752],
    [2, 2.221, 0.4607, -1.6721], [3, -0.5599, 2.613, 0.8941], [1, 1.2158, -2.1794, 1.3288], [2, 1.0918, 0.874, -2.4581], [3, -1.5765, 1.8018, 1.5045],
    [1, 2.3098, -1.2617, 1.3106], [2, 1.7098, 1.8057, -1.5694], [3, -0.3195, 1.967, 2.1622]];

  function apart(p, q) { return 100 * Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var d = LITHIUM.map(function (l) { return apart(CARBON[v.atom - 1], l); }).sort(function (a, b) { return a - b; });
      return { near: d[0], third: d[2], across: d[3], say: v.atom === 1 ? "axis" : "side" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE };
      var mol = { atoms: CARBON.map(function (p) { return ["C"].concat(p); }), bonds: [] };
      HYDROGEN.forEach(function (h) { mol.bonds.push([h[0], mol.atoms.length, 1]); mol.atoms.push(["H"].concat(h.slice(1))); });
      var out = S.molecule(mol, o, t.f2);
      CARBON.forEach(function (c, i) {                          // the twelve edges, from surface to surface
        LITHIUM.forEach(function (l) {
          var d = apart(c, l) / 100, chosen = i === v.atom - 1;
          if (d > 3) return;
          var e = [0.36 / d, 1 - R / d].map(function (s) { return S.place([0, 1, 2].map(function (k) { return c[k] + s * (l[k] - c[k]); }), o); });
          out.push({ z: (e[0].z + e[1].z) / 2, svg: '<line class="stick" style="' + (chosen ? "stroke:" + MARK + ";stroke-width:6" : "opacity:0.55") + '" x1="' + t.f2(e[0].x) + '" y1="' +
            t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' + t.f2(e[1].y) + '"/>' });
        });
      });
      LITHIUM.forEach(function (l) {
        var p = S.place(l, o), r = R * SCALE * p.f;
        out.push({ z: p.z, svg: '<circle class="atom" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(r) + '" fill="#CBD2DA"/><text class="symbol" x="' + t.f2(p.x) + '" y="' +
          t.f2(p.y + 0.34 * r) + '" font-size="' + t.f2(r) + '" fill="#1F2328" text-anchor="middle">Li</text>' });
      });
      var q = S.place(CARBON[v.atom - 1], o);
      out.push({ z: q.z + 0.01, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(0.42 * SCALE * q.f) + '" style="fill:none;stroke:' + MARK + ';stroke-width:3"/>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
