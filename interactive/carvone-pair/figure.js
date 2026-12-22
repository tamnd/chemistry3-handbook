/* F4, chapter 11: the two hands of carvone. The places are those of structures/carvone-r.yaml, a calculated shape, turned as
   in figs/F4/f4-11-carvone-pair.py and with the middle of the C and O atoms at zero. The right molecule is its mirror image. */
chbFigure("carvone-pair", (function () {
  var S = chbSpace, W = 440, H = 224, SCALE = 20;
  var R = { atoms: [
    ["C", 3.189, -1.224, -0.733], ["C", 1.844, -0.755, -0.278], ["C", 1.125, -1.353, 0.686],
    ["C", -0.247, -0.922, 1.12], ["C", -0.943, -0.015, 0.086], ["C", 0.031, 1.079, -0.371],
    ["C", 1.301, 0.475, -0.931], ["O", 1.915, 1.012, -1.851], ["C", -2.288, 0.488, 0.613],
    ["C", -3.387, -0.544, 0.68], ["C", -2.54, 1.758, 0.977], ["H", 3.517, -2.114, -0.182],
    ["H", 3.942, -0.444, -0.578], ["H", 3.166, -1.483, -1.796], ["H", 1.532, -2.226, 1.193],
    ["H", -0.849, -1.824, 1.279], ["H", -0.164, -0.416, 2.091], ["H", -1.162, -0.627, -0.802],
    ["H", -0.433, 1.684, -1.16], ["H", 0.319, 1.743, 0.452], ["H", -3.143, -1.323, 1.408],
    ["H", -3.529, -1.011, -0.3], ["H", -4.346, -0.107, 0.977], ["H", -1.792, 2.542, 0.939],
    ["H", -3.523, 2.059, 1.331]
  ], bonds: [
    [0, 1, 1], [1, 2, 2], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 1, 1], [6, 7, 2], [4, 8, 1], [8, 9, 1],
    [8, 10, 2], [0, 11, 1], [0, 12, 1], [0, 13, 1], [2, 14, 1], [3, 15, 1], [3, 16, 1], [4, 17, 1], [5, 18, 1],
    [5, 19, 1], [9, 20, 1], [9, 21, 1], [9, 22, 1], [10, 23, 1], [10, 24, 1]
  ] };
  function heavy(s) { return s !== "H"; }
  function moved(m, f) { return { atoms: m.atoms.map(function (a) { return [a[0]].concat(f([a[1], a[2], a[3]])); }), bonds: m.bonds }; }
  function skeleton(m) {
    return { atoms: m.atoms.filter(function (a) { return heavy(a[0]); }),
      bonds: m.bonds.filter(function (b) { return heavy(m.atoms[b[0]][0]) && heavy(m.atoms[b[1]][0]); }) };
  }
  var L = moved(R, function (p) { return [-p[0], p[1], p[2]]; });          // the mirror stands between the two
  var FIT = S.fit(R, L, heavy);

  /* the two molecules as they stand after the turns: with the mirror the image turns the other way */
  function stand(v) {
    if (v.show === 1) return [moved(R, function (p) { return S.view(p, v.turn, v.tilt); }), moved(L, function (p) { return S.view(p, -v.turn, v.tilt); })];
    if (v.show === 2) return [R, moved(L, function (p) { return S.view(p, v.turn, v.tilt); })];
    return [R, FIT.molecule].map(function (m) { return moved(m, function (p) { return S.view(p, v.turn, v.tilt); }); });
  }
  /* the root mean square distance between like atoms, C and O only, with the two middles on each other */
  function misfit(a, b) {
    var n = 0, sum = 0;
    a.atoms.forEach(function (p, i) {
      if (!heavy(p[0])) return;
      var q = b.atoms[i];
      n += 1;
      sum += Math.pow(p[1] - q[1], 2) + Math.pow(p[2] - q[2], 2) + Math.pow(p[3] - q[3], 2);
    });
    return Math.sqrt(sum / n);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var two = stand(v);
      return { now: misfit(two[0], two[1]), best: FIT.misfit, say: v.show === 1 ? "mirror" : v.show === 2 ? "one" : "laid" };
    },
    draw: function (v, m, t) {
      var two = stand(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', o = { turn: 0, tilt: 0, cy: 100, scale: SCALE };
      function name(x, letter) { return '<text class="lab" x="' + x + '" y="' + (H - 8) + '" text-anchor="middle">(<tspan class="it">' + letter + "</tspan>)-carvone</text>"; }
      if (v.show === 3) {
        o = Object.assign(o, { cx: W / 2, cy: H / 2, scale: 27 });
        return out + S.paint(S.molecule(skeleton(two[0]), o, t.f2).concat(S.molecule(skeleton(two[1]), Object.assign({ ghost: true }, o), t.f2)));
      }
      if (v.show === 1) out += '<rect x="217" y="12" width="6" height="184" fill="currentColor" fill-opacity="0.2"/><text class="num" x="220" y="' + (H - 8) + '" text-anchor="middle">' + (t.lang === "vi" ? "gương" : "mirror") + "</text>";
      return out + S.paint(S.molecule(two[0], Object.assign({}, o, { cx: 110 }), t.f2)) + S.paint(S.molecule(two[1], Object.assign({}, o, { cx: 330 }), t.f2)) + name(110, "R") + name(330, "S");
    },
  };
})());
