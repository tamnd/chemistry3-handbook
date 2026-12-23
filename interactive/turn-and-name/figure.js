/* S14, chapter 6: seven shapes in grey. x is to the right, y is up, and z comes toward the reader. Each shape is placed so that
   its view from the front (turn 0, tilt 0) can be taken for another shape. */
chbFigure("turn-and-name", (function () {
  var S = chbSpace, W = 420, H = 280, BOND = 1.35, RAD = Math.PI / 180;
  var A = Math.sqrt(2 / 3), B = Math.sqrt(1 / 3), BENT = 52.25 * RAD;

  function ring(z, start) {                           // three unit vectors around the line of sight, at the height z
    var s = Math.sqrt(1 - z * z);
    return [0, 120, 240].map(function (d) { return [s * Math.sin((start + d) * RAD), s * Math.cos((start + d) * RAD), z]; });
  }
  var LOW = Math.sqrt(1 - (1 - Math.cos(106.7 * RAD)) / 1.5);
  var LIST = [
    { say: "tetrahedron", ends: [[A, 0, B], [-A, 0, B], [0, A, -B], [0, -A, -B]] },
    { say: "pyramid", ends: ring(LOW, 0) },
    { say: "bent", ends: [[Math.sin(BENT), 0, Math.cos(BENT)], [-Math.sin(BENT), 0, Math.cos(BENT)]] },
    { say: "octahedron", ends: [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]] },
    { say: "triangle", ends: ring(0, 0) },
    { say: "straight", ends: [[1, 0, 0], [-1, 0, 0]] },
    { say: "double", ends: [[0, 1, 0], [0, -1, 0], [0, 0, -1], [Math.sin(60 * RAD), 0, 0.5], [-Math.sin(60 * RAD), 0, 0.5]] }
  ];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var one = LIST[v.n - 1];
      return { ends: one.ends, atoms: one.ends.length, say: v.show ? one.say : "hidden" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 74 }, parts = [], f = t.f2;
      function ball(p, r, fill) {
        var a = S.place(p, o);
        return { z: a.z, svg: '<circle cx="' + f(a.x) + '" cy="' + f(a.y) + '" r="' + f(r * o.scale * a.f) + '" fill="' + fill + '" stroke="#1a1a1a"/>' };
      }
      m.ends.forEach(function (p) {
        var a = S.place(p.map(function (x) { return 0.25 * x; }), o), b = S.place(p.map(function (x) { return (BOND - 0.19) * x; }), o);
        parts.push({ z: b.z / 2, svg: '<line class="stick" x1="' + f(a.x) + '" y1="' + f(a.y) + '" x2="' + f(b.x) + '" y2="' + f(b.y) + '"/>' });
        parts.push(ball(p.map(function (x) { return BOND * x; }), 0.21, "#cfd0d4"));
      });
      parts.push(ball([0, 0, 0], 0.27, "#8a9099"));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
