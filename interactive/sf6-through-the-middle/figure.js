/* F7, chapter 1: the six fluorine atoms of sulfur hexafluoride on their straight ways through the middle; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("sf6-through-the-middle", (function () {
  var S = chbSpace, W = 400, H = 290, R = 1.5607, PURPLE = "#86198F";
  var OLD = [[0, R, 0], [0, -R, 0], [0, 0, R], [0, 0, -R], [R, 0, 0], [-R, 0, 0]];

  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var s = (100 - 2 * v.way) / 100;
      return { far: R * Math.abs(s), say: v.way === 0 ? "start" : v.way === 100 ? "done" : v.way === 50 ? "middle" : "way" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 62 }, s = (100 - 2 * v.way) / 100, ends = v.way === 0 || v.way === 100;
      var now = OLD.map(function (p) { return p.map(function (x) { return s * x; }); });
      var mol = { atoms: [["S", 0, 0, 0]].concat(now.map(function (p) { return ["F"].concat(p); })), bonds: ends ? now.map(function (p, i) { return [0, i + 1, 1]; }) : [] };
      var pieces = S.molecule(mol, o, t.f2);
      OLD.forEach(function (p, i) {
        pieces.push(ring(p, 0.45, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.4" stroke-dasharray="5 4"'));
        if (i % 2 === 0) pieces = pieces.concat(seg(p, OLD[i + 1], o, t, 'stroke="' + PURPLE + '" stroke-width="1.4" stroke-dasharray="2 3"'));
        if (v.way !== 50) pieces.push(word(now[i], String(i + 1), o, t, 21, -14));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
