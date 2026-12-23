/* S13, chapter 7: the three p clouds of hydrogen in one frame, to turn; see figure.yaml. Each dot is one look, drawn from the
   square of the orbital by chbSpace.cloud with a fixed seed. One colour only: the sign of the orbital waits for Volume P1. */
chbFigure("three-p-turn", (function () {
  var S = chbSpace, DOTS = 700, M = [1, -1, 0], SCALE = 7.6, made = {};

  function dots(k) {
    if (!made[k]) made[k] = S.cloud(2, 1, M[k], DOTS, 977014655 + 1000 * k);
    return made[k];
  }
  function chosen(v) {
    return v.k < 4 ? dots(v.k - 1) : [0, 1, 2].reduce(function (all, k) { return all.concat(dots(k).slice(0, 400)); }, []);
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
    model: function (v) {
      var one = 0, all = chosen(v), axis = v.k - 1;
      if (v.k < 4) all.forEach(function (d) { if (d[axis] > 0) one++; });
      else all.forEach(function (d) { if (d[2] > 0) one++; });
      return { one: one, other: all.length - one, say: ["x", "y", "z", "all"][v.k - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 118, scale: SCALE };
      var name = v.k < 4 ? "2p" : "2p, 2p, 2p";
      return '<rect class="bg" x="0" y="0" width="400" height="236"/>' + axes(o, t) + S.paint(chosen(v).map(function (d) {
        var p = S.place([d[1], d[2], d[0]], o, true);
        return { z: p.z, svg: '<circle class="speck plus" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="1.6"/>' };
      })) + '<text class="lab" x="10" y="20">' + name + "</text>";
    },
  };
})());
