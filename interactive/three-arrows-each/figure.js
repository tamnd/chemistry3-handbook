/* F7, chapter 8: water with nine arrows, of which one moves its atom; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("three-arrows-each", (function () {
  var S = chbSpace, W = 440, H = 290, AT = [[0.0, 0.0, 0.0], [0.0, -0.7574, -0.5866], [0.0, 0.7574, -0.5866]], COLOUR = ["#9F1239", "#3F6212", "#475569"];

  function arrow(p, q, colour, width, t) {                      // an arrow on the page, with its head
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 6 + 1.4 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 0.6 * L * Math.cos(a)) + '" y2="' + t.f2(q[1] - 0.6 * L * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"/>' +
      '<path fill="' + colour + '" d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.45) + "L" + back(-0.45) + 'Z"/>';
  }
  function room(p) { return [p[1], p[2], p[0]]; }               // in this volume x is to the reader, y to the right, z up
  function shot(p, u, k, o, t, colour) {                        // the arrow k u from the atom at p, as a piece; one along the look is a dot or a cross
    var a = S.place(room(p), o), b = S.place(room([0, 1, 2].map(function (i) { return p[i] + k * u[i]; })), o), L = Math.hypot(u[0], u[1], u[2]);
    var dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy), r = 0.3 * o.scale;
    if (L < 0.03) return { z: a.z, svg: "" };
    if (d < 0.2 * k * L * o.scale) {
      var x = a.x + r + 9, y = a.y - r, c = '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6" fill="#FFFFFF" stroke="' + colour + '" stroke-width="1.5"/>';
      return { z: 99, svg: c + (b.z > a.z ? '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="2" fill="' + colour + '"/>' :
        '<path d="M' + t.f2(x - 4) + " " + t.f2(y - 4) + "l8 8m0 -8l-8 8" + '" stroke="' + colour + '" stroke-width="1.5"/>') };
    }
    var e = [dx / d, dy / d], long = Math.max(d, 14);
    return { z: Math.max(a.z, b.z) + 0.02, svg: arrow([a.x + r * e[0], a.y + r * e[1]], [a.x + (r + long) * e[0], a.y + (r + long) * e[1]], colour, 2.6, t) };
  }
  function sub(p, q) { return [p[0] - q[0], p[1] - q[1], p[2] - q[2]]; }
  function long(p) { return Math.hypot(p[0], p[1], p[2]); }
  function angle(p, q) { return Math.acos((p[0] * q[0] + p[1] * q[1] + p[2] * q[2]) / long(p) / long(q)) * 180 / Math.PI; }
  function moved(v) {
    var k = v.which - 1;
    return AT.map(function (p, i) { p = p.slice(); if (i === Math.floor(k / 3)) p[k % 3] += v.step / 100; return p; });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = moved(v), a = sub(p[1], p[0]), b = sub(p[2], p[0]);
      return { one: long(a), two: long(b), bend: angle(a, b), say: v.step === 0 ? "rest" : ["oxygen", "left", "right"][Math.floor((v.which - 1) / 3)] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 122, scale: 88 }, now = moved(v), pieces = S.molecule({ atoms: now.map(function (p, i) { return ["OHH"[i]].concat(room(p)); }), bonds: [[0, 1, 1], [0, 2, 1]] }, o, t.f2);
      now.forEach(function (p, i) {
        [0, 1, 2].forEach(function (j) { var u = [0, 0, 0]; u[j] = 1; pieces.push(shot(p, u, 0.42, o, t, 3 * i + j === v.which - 1 ? COLOUR[j] : "#B8C0CC")); });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<text class="lab" x="12" y="278">' + ["O", "H1", "H2"][Math.floor((v.which - 1) / 3)] + ", " + "xyz"[(v.which - 1) % 3] + "</text>";
    },
  };
})());
