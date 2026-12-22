/* F1, chapter 8: the same shares of two edges, while the angle between the edges changes. */
chbFigure("lean-the-axes", (function () {
  var W = 420, H = 270, EDGE = 4.506, K = 44, FIRST = "#2F6690", SECOND = "#B3471B", SUM = "#0F6868";
  function arrow(p, q, colour, t) {
    var dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy);
    if (l < 3) return "";
    dx /= l; dy /= l;
    var h = Math.min(10, 0.6 * l), x = q[0] - h * dx, y = q[1] - h * dy;
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '" stroke="' + colour +
      '" stroke-width="2.6"/><polygon fill="' + colour + '" points="' + t.f2(q[0]) + "," + t.f2(q[1]) + " " + t.f2(x - 0.42 * h * dy) + "," +
      t.f2(y + 0.42 * h * dx) + " " + t.f2(x + 0.42 * h * dy) + "," + t.f2(y - 0.42 * h * dx) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "gamma" },
    model: function (v) {
      var x = v.x / 6, y = v.y / 6, c = v.gamma === 90 ? 0 : Math.cos(v.gamma * Math.PI / 180), extra = 2 * x * y * c;
      function cut(d) { return Math.round(1e4 * d) / 1e4; }
      return { far: cut(EDGE * Math.sqrt(x * x + y * y + extra)), square: cut(EDGE * Math.sqrt(x * x + y * y)),
        say: extra === 0 ? "same" : extra < 0 ? "shorter" : "longer" };
    },
    draw: function (v, m, t) {
      var g = v.gamma * Math.PI / 180, L = K * EDGE, ox = 118, oy = 232;
      var at = function (x, y) { return [ox + L * (x + y * Math.cos(g)), oy - L * y * Math.sin(g)]; };
      var text = function (p, words, colour, dx, dy) {
        return '<text class="lab" x="' + t.f2(p[0] + dx) + '" y="' + t.f2(p[1] + dy) + '" text-anchor="middle"' + (colour ? ' style="fill:' + colour + '"' : "") +
          ">" + words + "</text>";
      };
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, p, q;
      for (k = 0; k <= 6; k++) {
        p = at(k / 6, 0); q = at(k / 6, 1);
        out += '<line class="' + (k % 6 ? "grid" : "axis") + '" x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>';
        p = at(0, k / 6); q = at(1, k / 6);
        out += '<line class="' + (k % 6 ? "grid" : "axis") + '" x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>';
      }
      var zero = at(0, 0), one = at(v.x / 6, 0), end = at(v.x / 6, v.y / 6);
      out += '<line x1="' + t.f2(zero[0]) + '" y1="' + t.f2(zero[1]) + '" x2="' + t.f2(end[0]) + '" y2="' + t.f2(end[1]) + '" stroke="' + SUM +
        '" stroke-width="2" stroke-dasharray="5 4"/>';
      out += arrow(zero, one, FIRST, t) + arrow(one, end, SECOND, t);
      out += '<circle cx="' + t.f2(end[0]) + '" cy="' + t.f2(end[1]) + '" r="11" fill="#C30503" stroke="#1F2328"/>' +
        '<text class="symbol" x="' + t.f2(end[0]) + '" y="' + t.f2(end[1] + 4.5) + '" font-size="13" fill="#FFFFFF" text-anchor="middle">O</text>';
      out += text(at(1, 0), "a", FIRST, 8, 14) + text(at(0, 1), "b", SECOND, -10, 2) + text(zero, v.gamma.toFixed(0) + "°", "", -6, 16);
      return out;
    },
  };
})());
