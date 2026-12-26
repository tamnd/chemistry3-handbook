/* F7, chapter 8: methane with five angles that you set and a sixth one that has no choice; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("six-angles-five-bends", (function () {
  var S = chbSpace, W = 460, H = 280, T0 = Math.acos(-1 / 3) * 180 / Math.PI, KEYS = ["a", "b", "c", "d", "e"], PAIR = ["1-2", "1-3", "1-4", "2-3", "2-4", "3-4"];

  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function dot(p, q) { return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]; }
  function four(v) {                                            // four arrows of length 1 with the five angles; the third and the fourth on two sides of the first pair
    var c = KEYS.map(function (k) { return Math.cos((T0 + v[k]) * Math.PI / 180); }), s = Math.sqrt(1 - c[0] * c[0]), one = [0, 0, 1], two = [s, 0, c[0]];
    function other(x, y, side) { var a = (y - x * c[0]) / s; return [a, side * Math.sqrt(1 - a * a - x * x), x]; }
    return [one, two, other(c[1], c[3], -1), other(c[2], c[4], 1)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = four(v), six = Math.acos(dot(e[2], e[3])) * 180 / Math.PI, own = KEYS.map(function (k) { return v[k]; });
      var sum = own.reduce(function (a, b) { return a + b; }, 0) + six - T0, lo = Math.min.apply(null, own), hi = Math.max.apply(null, own);
      return { six: six, sum: Math.abs(sum) < 1e-7 ? 0 : sum, say: lo === 0 && hi === 0 ? "rest" : lo > 0 ? "all" : hi < 0 ? "less" : "mixed" };
    },
    draw: function (v, m, t) {
      var o = { turn: -20, tilt: 12, cx: 118, cy: 150, scale: 82 }, e = four(v).map(function (p) { return [p[1], p[2], p[0]]; });
      var mol = { atoms: [["C", 0, 0, 0]].concat(e.map(function (p) { return ["H", 1.087 * p[0], 1.087 * p[1], 1.087 * p[2]]; })), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] };
      var pieces = S.molecule(mol, o, t.f2), out = [], d = KEYS.map(function (k) { return v[k]; }).concat([m.six - T0]);
      e.forEach(function (p, i) { pieces.push(word(p.map(function (x) { return 1.5 * x; }), String(i + 1), o, t, 0, 5)); });
      d.forEach(function (x, i) {
        var y = 40 + 34 * i, w = Math.min(75, Math.abs(x) * 2.5);
        out.push('<text class="lab" x="246" y="' + (y + 5) + '">' + PAIR[i] + '</text>');
        out.push('<rect x="' + t.f2(x < 0 ? 355 - w : 355) + '" y="' + (y - 9) + '" width="' + t.f2(w) + '" height="18" fill="' + (x < 0 ? "#99D5CF" : "#0F766E") + '"' + (i === 5 ? ' stroke="#BE123C" stroke-width="2"' : "") + "/>");
      });
      out.push('<line x1="355" y1="24" x2="355" y2="226" stroke="#6B7280"/>');
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + out.join("");
    },
  };
})());
