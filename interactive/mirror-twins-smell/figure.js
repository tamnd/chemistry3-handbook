/* E3, chapter 9: the two hands of carvone before a mirror, and each of them before a pocket with four marks. The places are those
   of structures/carvone-r.yaml, a calculated shape, turned as in figs/E3/e3-09-mirror-twins-smell.py, with the middle of the C and
   O atoms at zero. The hand of caraway is the mirror image. The pocket is a model that was made to fit the hand of spearmint. */
chbFigure("mirror-twins-smell", (function () {
  var S = chbSpace, W = 440, H = 232, NEAR = 0.8, FIND = [60, -30];
  var PLACES = [["C", 3.189, -1.224, -0.733], ["C", 1.844, -0.755, -0.278], ["C", 1.125, -1.353, 0.686], ["C", -0.247, -0.922, 1.12],
    ["C", -0.943, -0.015, 0.086], ["C", 0.031, 1.079, -0.371], ["C", 1.301, 0.475, -0.931], ["O", 1.915, 1.012, -1.851],
    ["C", -2.288, 0.488, 0.613], ["C", -3.387, -0.544, 0.68], ["C", -2.54, 1.758, 0.977]];
  var BONDS = [[0, 1, 1], [1, 2, 2], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 1, 1], [6, 7, 2], [4, 8, 1], [8, 9, 1], [8, 10, 2]];
  var MARKS = [[7, "O"], [0, "CH\u2083"], [9, "CH\u2083"], [10, "CH\u2082"]];
  var SPEARMINT = { atoms: PLACES, bonds: BONDS };
  function each(m, f) { return { atoms: m.atoms.map(function (a) { return [a[0]].concat(f([a[1], a[2], a[3]])); }), bonds: m.bonds }; }
  function turned(m, a, b) { return each(m, function (p) { return S.view(p, a, b); }); }
  /* the way back from a turn and a tilt */
  function back(p, a, b) { return S.view(S.view(p, 0, -b), -a, 0); }
  function hide(m) { return each(m, function (p) { return back(p, FIND[0], FIND[1]); }); }
  var CARAWAY = each(SPEARMINT, function (p) { return [-p[0], p[1], p[2]]; });
  var LAID = S.fit(SPEARMINT, CARAWAY).molecule;                 // caraway as near to spearmint as a turn can bring it
  var HANDS = [hide(SPEARMINT), hide(LAID)];

  function gaps(m) {
    return MARKS.map(function (k) {
      var p = PLACES[k[0]], q = m.atoms[k[0]];
      return Math.hypot(p[1] - q[1], p[2] - q[2], p[3] - q[3]);
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      if (v.show === 1) return { hits: null, far: null, say: "mirror" };
      var g = gaps(turned(HANDS[v.show - 2], v.turn, v.tilt)), n = g.filter(function (d) { return d < NEAR; }).length;
      return { hits: n, far: Math.max.apply(null, g), say: n === 4 ? "sits" : v.show === 2 ? "seek" : "never" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', o = { turn: 0, tilt: 0, cy: 104, scale: 21 };
      function text(x, y, s, c) { return '<text class="' + (c || "lab") + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
      var names = vi ? ["bạc hà lục", "caraway"] : ["spearmint", "caraway"];
      if (v.show === 1) {
        out += '<rect x="217" y="10" width="6" height="190" fill="currentColor" fill-opacity="0.2"/>' + text(220, H - 8, vi ? "gương" : "mirror", "num");
        out += S.paint(S.molecule(turned(SPEARMINT, v.turn, v.tilt), Object.assign({ cx: 108 }, o), t.f2));
        out += S.paint(S.molecule(turned(CARAWAY, -v.turn, v.tilt), Object.assign({ cx: 332 }, o), t.f2));
        return out + text(108, H - 8, names[0]) + text(332, H - 8, names[1]);
      }
      var hand = turned(HANDS[v.show - 2], v.turn, v.tilt), near = gaps(hand);
      MARKS.forEach(function (k, i) {
        var p = PLACES[k[0]], f = 14 / (14 - p[3]), x = W / 2 + o.scale * f * p[1], y = o.cy - o.scale * f * p[2], r = NEAR * o.scale;
        var far = Math.hypot(p[1], p[2]);
        out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + t.f2(r) + '" fill="currentColor" fill-opacity="' + (near[i] < NEAR ? 0.28 : 0.05) +
          '" stroke="currentColor" stroke-width="1.2"' + (near[i] < NEAR ? "" : ' stroke-dasharray="4 3"') + "/>";
        out += text(t.f2(x + 35 * p[1] / far), t.f2(y - 34 * p[2] / far + 4), k[1], "num");
      });
      out += S.paint(S.molecule(hand, Object.assign({ cx: W / 2 }, o), t.f2));
      return out + text(W / 2, H - 8, (vi ? "phân tử của " : "the hand of ") + names[v.show - 2]);
    },
  };
})());
