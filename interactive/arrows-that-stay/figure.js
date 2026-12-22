/* F1, chapter 9: an arrow and its image under a matrix, for each direction of the arrow. */
chbFigure("arrows-that-stay", (function () {
  var W = 420, H = 270, X = 210, Y = 138, AFTER = "#B3471B", KEEP = "#0F6868", C = Math.cos(Math.PI / 6);
  var M = { 1: [0.8, 0.11, 0.2, 0.89], 2: [2, 1, 1, 2], 3: [C, -0.5, 0.5, C] }, SCALE = { 1: 110, 2: 42, 3: 110 };
  function image(w, a) {
    var m = M[w], x = Math.cos(a), y = Math.sin(a);
    return [m[0] * x + m[1] * y, m[2] * x + m[3] * y];
  }
  function cut(d, n) { var k = Math.pow(10, n); return (Math.round(k * d) || 0) / k; }
  function arrow(q, colour, width, t) {
    var l = Math.hypot(q[0], q[1]), dx = q[0] / l, dy = q[1] / l, h = 11, x = q[0] - h * dx, y = q[1] - h * dy;
    var p = function (a, b) { return t.f2(X + a) + "," + t.f2(Y + b); };
    return '<line x1="' + X + '" y1="' + Y + '" x2="' + t.f2(X + x) + '" y2="' + t.f2(Y + y) + '" stroke="' + colour + '" stroke-width="' + width +
      '"/><polygon fill="' + colour + '" points="' + p(q[0], q[1]) + " " + p(x - 0.42 * h * dy, y + 0.42 * h * dx) + " " +
      p(x + 0.42 * h * dy, y - 0.42 * h * dx) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "angle" },
    model: function (v) {
      var a = v.angle * Math.PI / 180, u = image(v.which, a), d = Math.atan2(u[1], u[0]) - a;
      d = Math.atan2(Math.sin(d), Math.cos(d)) * 180 / Math.PI;
      return { turned: cut(d, 3), factor: cut(Math.hypot(u[0], u[1]), 4), say: v.which === 3 ? "never" : Math.abs(d) < 0.5 ? "stays" : "turns" };
    },
    draw: function (v, m, t) {
      var k = SCALE[v.which], a = v.angle * Math.PI / 180, u = image(v.which, a), i, q, path = "";
      for (i = 0; i <= 72; i++) {
        q = image(v.which, i * Math.PI / 36);
        path += (i ? "L" : "M") + t.f2(X + k * q[0]) + " " + t.f2(Y - k * q[1]);
      }
      var stays = m.say === "stays", colour = stays ? KEEP : AFTER;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        '<circle class="grid" cx="' + X + '" cy="' + Y + '" r="' + k + '" fill="none"/>' +
        '<path d="' + path + '" fill="none" stroke="' + AFTER + '" stroke-width="1" stroke-dasharray="3 4"/>';
      if (stays) {
        out += '<line x1="' + t.f2(X - 140 * Math.cos(a)) + '" y1="' + t.f2(Y + 140 * Math.sin(a)) + '" x2="' + t.f2(X + 140 * Math.cos(a)) +
          '" y2="' + t.f2(Y - 140 * Math.sin(a)) + '" stroke="' + KEEP + '" stroke-width="1" stroke-dasharray="6 4"/>';
      }
      out += arrow([k * u[0], -k * u[1]], colour, stays ? 5 : 3, t) + arrow([k * Math.cos(a), -k * Math.sin(a)], "#6B7280", 1.8, t);
      out += '<text class="lab" x="10" y="20">' + (t.lang === "vi" ? "xám: mũi tên" : "grey: the arrow") + "</text>" +
        '<text class="lab" x="10" y="38" style="fill:' + colour + '">' + (t.lang === "vi" ? "màu: sau ma trận" : "colour: after the matrix") + "</text>";
      return out;
    },
  };
})());
