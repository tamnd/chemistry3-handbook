/* S13, chapter 7: the five d clouds of energy step 3 of hydrogen, to turn; see figure.yaml. Each dot is one look, drawn from the
   square of the orbital by chbSpace.cloud with a fixed seed. One colour only, and no names. */
chbFigure("d-has-more-leaves", (function () {
  var S = chbSpace, DOTS = 900, M = [-1, 1, -2, 2, 0], SCALE = 4.3, made = {};

  function dots(k) {
    if (!made[k]) made[k] = S.cloud(3, 2, M[k], DOTS, 977014655 + 1000 * k);
    return made[k];
  }
  function axes(o, t) {
    return [["x", [0, 0, 1]], ["y", [1, 0, 0]], ["z", [0, 1, 0]]].map(function (a) {
      function at(s) { return S.place(a[1].map(function (x) { return s * x / o.scale; }), o, true); }
      var p = at(-94), q = at(94), w = at(103);
      return S.line([p.x, p.y], [q.x, q.y], "tick", t.f2) + '<text class="lab it" x="' + t.f2(w.x) + '" y="' + t.f2(w.y + 4) +
        '" text-anchor="middle">' + a[0] + "</text>";
    }).join("");
  }

  return {
    view: "0 0 400 236",
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { leaves: v.k === 5 ? 2 : 4, rings: v.k === 5 ? 1 : 0, say: v.k === 5 ? "ring" : v.k === 4 ? "on" : "four" }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 118, scale: SCALE };
      return '<rect class="bg" x="0" y="0" width="400" height="236"/>' + axes(o, t) + S.paint(dots(v.k - 1).map(function (d) {
        var p = S.place([d[1], d[2], d[0]], o, true);
        return { z: p.z, svg: '<circle class="speck plus" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="1.6"/>' };
      })) + '<text class="lab" x="10" y="20">3d</text>';
    },
  };
})());
