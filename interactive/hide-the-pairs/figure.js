/* S14, chapter 6: methane, ammonia and water. The atoms keep their places, and the reader shows or hides the lone pairs. The
   directions of the bonds have the measured angles; the angle is computed from them again for the readout. */
chbFigure("hide-the-pairs", (function () {
  var S = chbSpace, W = 420, H = 280, BOND = 1.35, RAD = Math.PI / 180;

  function pyramid(degrees) {                         // three bonds downward with this angle between each two of them
    var s = Math.sqrt((1 - Math.cos(degrees * RAD)) / 1.5), y = -Math.sqrt(1 - s * s);
    return [-10, 110, 230].map(function (d) { return [s * Math.sin(d * RAD), y, s * Math.cos(d * RAD)]; });
  }
  var BENT = 52.25 * RAD, A = Math.sqrt(2 / 3), B = Math.sqrt(1 / 3), IDEAL = Math.acos(-1 / 3) / RAD;
  var LIST = [
    { name: "methane", middle: "C", fill: "#3c4048", bonds: [[0, 1, 0]].concat(pyramid(IDEAL)), pairs: [] },
    { name: "ammonia", middle: "N", fill: "#0b50d0", bonds: pyramid(106.7), pairs: [[0, 1, 0]] },
    { name: "water", middle: "O", fill: "#c40000", bonds: [[-Math.sin(BENT), -Math.cos(BENT), 0], [Math.sin(BENT), -Math.cos(BENT), 0]],
      pairs: [[0, B, A], [0, B, -A]] }
  ];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var one = LIST[v.n - 1], p = one.bonds[0], q = one.bonds[1], dot = p[0] * q[0] + p[1] * q[1] + p[2] * q[2];
      return { one: one, atoms: one.bonds.length, pairs: one.pairs.length, angle: Math.acos(dot) / RAD,
        say: one.pairs.length ? one.name + v.show : one.name };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 74 }, parts = [], mid = S.place([0, 0, 0], o), f = t.f2;
      function ball(p, r, letter, fill, ink) {
        var a = S.place(p, o);
        return { z: a.z, svg: '<circle cx="' + f(a.x) + '" cy="' + f(a.y) + '" r="' + f(r * o.scale * a.f) + '" fill="' + fill +
          '" stroke="#1a1a1a"/><text class="lab" style="fill:' + ink + '" x="' + f(a.x) + '" y="' + f(a.y + 4) +
          '" text-anchor="middle">' + letter + "</text>" };
      }
      function pair(p) {                               // a lone pair: a drop from the centre with two electrons
        var end = S.place(p.map(function (x) { return 0.79 * x; }), o), r = 0.36 * o.scale * end.f;
        var dx = mid.x - end.x, dy = mid.y - end.y, far = Math.hypot(dx, dy), u = far > 1 ? [-dy / far, dx / far] : [1, 0];
        function dot(s) {
          return '<circle cx="' + f(end.x + s * r * u[0]) + '" cy="' + f(end.y + s * r * u[1]) + '" r="2.5" fill="#1a1a1a"/>';
        }
        var drop = "";
        if (far > 1.02 * r) {
          var back = Math.atan2(dy, dx), half = Math.acos(r / far);
          var on = [back + half, back - half].map(function (a) { return f(end.x + r * Math.cos(a)) + " " + f(end.y + r * Math.sin(a)); });
          drop = '<path d="M' + f(mid.x) + " " + f(mid.y) + "L" + on[0] + "A" + f(r) + " " + f(r) + " 0 1 1 " + on[1] +
            'Z" fill="#e8c9b8" stroke="#1a1a1a"/>';
        } else drop = '<circle cx="' + f(end.x) + '" cy="' + f(end.y) + '" r="' + f(r) + '" fill="#e8c9b8" stroke="#1a1a1a"/>';
        return { z: end.z, svg: drop + dot(0.4) + dot(-0.4) };
      }
      m.one.bonds.forEach(function (p) {
        var a = S.place(p.map(function (x) { return 0.25 * x; }), o), b = S.place(p.map(function (x) { return (BOND - 0.19) * x; }), o);
        parts.push({ z: b.z / 2, svg: '<line class="stick" x1="' + f(a.x) + '" y1="' + f(a.y) + '" x2="' + f(b.x) + '" y2="' + f(b.y) + '"/>' });
        parts.push(ball(p.map(function (x) { return BOND * x; }), 0.2, "H", "#ffffff", "#1a1a1a"));
      });
      if (v.show) m.one.pairs.forEach(function (p) { parts.push(pair(p)); });
      parts.push(ball([0, 0, 0], 0.27, m.one.middle, m.one.fill, "#ffffff"));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
