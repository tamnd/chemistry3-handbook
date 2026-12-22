/* P2, chapter 1: the coefficients of the flame of ethanol as a point in space. The view is the same as in
   figs/P2/p2-01-kernel-line.py: x is ethanol, up is carbon dioxide, and oxygen goes away from the reader. */
chbFigure("kernel-line", (function () {
  var W = 420, H = 268, TILT = 20, RAD = Math.PI / 180, SIZE = [46, 20, 22];

  function place(v) {                                             // the corner stays near the middle while the axes turn
    var cos = Math.cos(v.turn * RAD), sin = Math.sin(v.turn * RAD), ct = Math.cos(TILT * RAD), st = Math.sin(TILT * RAD);
    function raw(a, b, c) {
      var x = a * SIZE[0], y = c * SIZE[2], z = -b * SIZE[1];
      return [x * cos + z * sin, y * ct - (z * cos - x * sin) * st];
    }
    var mid = raw(1.6, 5, 3.4);
    return function (a, b, c) { var q = raw(a, b, c); return [W / 2 + q[0] - mid[0], H / 2 - q[1] + mid[1]]; };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn" },
    model: function (v) {
      var water = 3 * v.a, m = { ci: 2 * v.a, co: v.c, oi: v.a + 2 * v.b, oo: 2 * v.c + water, a: v.a };
      var c = m.ci === m.co, o = m.oi === m.oo;
      m.say = c && o ? (v.a === 1 ? "first" : "line") : c ? "oxygen" : o ? "carbon" : "both";
      return m;
    },
    draw: function (v, m, t) {
      var P = place(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      function line(cls, p, q) {
        out.push('<line class="' + cls + '" x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>');
      }
      function text(cls, p, s, dx, dy, anchor) {
        out.push('<text class="' + cls + '" x="' + t.f2(p[0] + dx) + '" y="' + t.f2(p[1] + dy) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>");
      }
      function sub(s) { return s.replace(/(\d)/g, '<tspan class="sub" dy="3">$1</tspan><tspan dy="-3">\u200b</tspan>'); }

      for (i = 0; i <= 3; i++) line("grid", P(i, 0, 0), P(i, 10, 0));
      for (i = 0; i <= 10; i += 2) line("grid", P(0, i, 0), P(3, i, 0));
      line("axis", P(0, 0, 0), P(3.3, 0, 0));
      line("axis", P(0, 0, 0), P(0, 10.8, 0));
      line("axis", P(0, 0, 0), P(0, 0, 7.5));
      for (i = 1; i <= 3; i++) text("num", P(i, 0, 0), i, 0, 13);
      for (i = 2; i <= 6; i += 2) text("num", P(0, 0, i), i, -6, 3.5, "end");
      for (i = 2; i <= 10; i += 2) text("num", P(3, i, 0), i, 6, 9, "start");
      text("lab", P(3.3, 0, 0), sub("C2H5OH"), 4, 5, "start");
      text("lab", P(0, 10.8, 0), sub("O2"), 5, -2, "start");
      text("lab", P(0, 0, 7.5), sub("CO2"), 0, -6);
      line("path", P(0, 0, 0), P(3.3, 9.9, 6.6));
      for (i = 1; i <= 3; i++) out.push('<circle class="dot-a" cx="' + t.f2(P(i, 3 * i, 2 * i)[0]) + '" cy="' + t.f2(P(i, 3 * i, 2 * i)[1]) + '" r="3"/>');
      var q = P(v.a, v.b, v.c), ok = m.say === "first" || m.say === "line";
      line("ref", P(v.a, 0, 0), P(v.a, v.b, 0));
      line("ref", P(v.a, v.b, 0), q);
      out.push('<circle class="' + (ok ? "dot-a" : "dot") + '" cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="' + (ok ? 7 : 5) + '"/>');
      text("lab", q, "(" + v.a + ", " + v.b + ", " + v.c + ")", 9, 4, "start");
      return out.join("");
    },
  };
})());
