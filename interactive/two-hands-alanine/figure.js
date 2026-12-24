/* B1, chapter 3: the two hands of alanine. The places are those of figs/B1/_b1_03_space.py, with the middle of the C, N and O atoms at zero. The
   right molecule is the mirror image of the left one. */
chbFigure("two-hands-alanine", (function () {
  var S = chbSpace, W = 440, H = 224, SCALE = 27;
  var R = { atoms: [
    ["C", -0.585, 0.147, -0.568], ["N", -1.784, -0.342, 0.123], ["C", 0.645, -0.354, 0.142], ["O", 0.614, -0.564, 1.373],
    ["O", 1.696, -0.563, -0.501], ["C", -0.585, 1.676, -0.568], ["H", -0.585, -0.215, -1.596], ["H", -1.742, 0.016, 1.065],
    ["H", -2.576, 0.1, -0.32], ["H", -1.85, -1.359, 0.102], ["H", -1.475, 2.04, -1.083], ["H", -0.586, 2.039, 0.459],
    ["H", 0.305, 2.041, -1.082]
  ], bonds: [
    [1, 0, 1], [1, 7, 1], [1, 8, 1], [0, 2, 1], [0, 5, 1], [0, 6, 1], [2, 3, 2], [2, 4, 1], [5, 10, 1], [5, 11, 1], [5, 12, 1], [1, 9, 1]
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
  /* the root mean square distance between like atoms, C, N and O only, with the two middles on each other */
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
      function name(x, letter) { return '<text class="lab" x="' + x + '" y="' + (H - 8) + '" text-anchor="middle">' + letter + "-alanine</text>"; }
      if (v.show === 3) {
        o = Object.assign(o, { cx: W / 2, cy: H / 2, scale: 34 });
        return out + S.paint(S.molecule(skeleton(two[0]), o, t.f2).concat(S.molecule(skeleton(two[1]), Object.assign({ ghost: true }, o), t.f2)));
      }
      if (v.show === 1) out += '<rect x="217" y="12" width="6" height="184" fill="currentColor" fill-opacity="0.2"/><text class="num" x="220" y="' + (H - 8) + '" text-anchor="middle">' + (t.lang === "vi" ? "gương" : "mirror") + "</text>";
      return out + S.paint(S.molecule(two[0], Object.assign({}, o, { cx: 110 }), t.f2)) + S.paint(S.molecule(two[1], Object.assign({}, o, { cx: 330 }), t.f2)) + name(110, "L") + name(330, "D");
    },
  };
})());
