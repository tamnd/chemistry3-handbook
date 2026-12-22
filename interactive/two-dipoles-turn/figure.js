/* P1, chapter 14: two dipoles of the size of water. The left one points to the right and stands still. The reader turns the
   right one and moves it away. The energy is that of two small dipoles, minus 2 k mu^2 / r^3 times the cosine of the turn.
   The accent is the force. */
chbFigure("two-dipoles-turn", (function () {
  var W = 400, H = 170, Y = 95, R = 38, L = 50, PM = 0.48, FULL = 2 * 1389.35 * Math.pow(1.85 / 4.803, 2);
  function f2(x) { return Math.round(100 * x) / 100; }
  function sign(x, y, s) { return '<text class="lab" x="' + f2(x) + '" y="' + f2(y + 5) + '" text-anchor="middle">' + s + "</text>"; }
  function body(out, x, turn) {
    var a = turn * Math.PI / 180, u = Math.cos(a), v = -Math.sin(a), n = 19;
    out.push('<circle cx="' + f2(x) + '" cy="' + Y + '" r="' + R + '" fill="currentColor" fill-opacity="0.12" stroke="currentColor"/>');
    out.push('<path d="M' + f2(x - n * u) + "," + f2(Y - n * v) + " L" + f2(x + n * u) + "," + f2(Y + n * v) +
      " M" + f2(x + n * u - 8 * u - 5 * v) + "," + f2(Y + n * v - 8 * v + 5 * u) + " L" + f2(x + n * u) + "," + f2(Y + n * v) +
      " L" + f2(x + n * u - 8 * u + 5 * v) + "," + f2(Y + n * v - 8 * v - 5 * u) + '" fill="none" stroke="currentColor" stroke-width="2.2"/>');
    out.push(sign(x + 29 * u, Y + 29 * v, "+"), sign(x - 29 * u, Y - 29 * v, "−"));
  }
  function arrow(out, x, long) {
    var k = long > 0 ? 1 : -1, y = 34;
    if (Math.abs(long) < 1.5) return;
    out.push('<path class="force" d="M' + f2(x) + "," + y + " h" + f2(long) + '"/>');
    if (Math.abs(long) > 6) out.push('<path class="force" d="M' + f2(x + long - 5 * k) + "," + (y - 4) + " l" + 5 * k + ",4 l" + -5 * k + ',4"/>');
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.cos(v.turn * Math.PI / 180), e = -FULL * c / Math.pow(v.r / 100, 3);
      if (Math.abs(c) < 1e-9) e = 0;
      return { e: e, say: e < 0 ? "pull" : e > 0 ? "push" : "none" };
    },
    draw: function (v, m) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = L + PM * v.r;
      body(out, L, 0);
      body(out, x, v.turn);
      arrow(out, L, -2.6 * m.e);
      arrow(out, x, 2.6 * m.e);
      return out.join("");
    },
  };
})());
