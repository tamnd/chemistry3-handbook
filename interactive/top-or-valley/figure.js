/* F7, chapter 12: a round surface that is a bowl, a plane or a dome, with a ball that you push; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("top-or-valley", (function () {
  var S = chbSpace, W = 400, H = 290;

  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { slope: Math.round(2e9 * v.bend * v.push) / 1e9 + 0, say: v.push === 0 ? "middle" : v.bend === 0 ? "level" : v.bend > 0 ? "back" : "down" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 100 }, pieces = [], i, j, q, c, b = v.bend;
      function at(r, g) { return S.place([r * Math.cos(g), 0.85 * b * (r * r - 0.5), r * Math.sin(g)], o); }
      for (i = 0; i < 6; i++) {
        for (j = 0; j < 30; j++) {
          q = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]].map(function (x) { return at(x[0] / 6, x[1] * Math.PI / 15); });
          c = (q[0].z + q[1].z + q[2].z + q[3].z) / 4;
          pieces.push({ z: c, svg: '<path d="M' + q.map(function (x) { return t.f2(x.x) + " " + t.f2(x.y); }).join("L") + 'Z" fill="' + (b < 0 ? "#E7B98C" : "#93B4F5") + '" fill-opacity="0.55" stroke="#fff" stroke-width="0.8"/>' });
        }
      }
      q = ring([v.push, 0.85 * b * (v.push * v.push - 0.5) + 0.09, 0], 0.09, o, t, 'fill="#BE123C" stroke="#fff" stroke-width="1.5"');
      q.z = 60;
      pieces.push(q);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
