/* F1, chapter 8: an arrow of 3 cm, a second one at an angle, and their sum. The circle is the path of the tip. */
chbFigure("sum-of-two", (function () {
  var W = 420, H = 270, K = 34, X0 = 118, Y0 = 135, LONG = 3;
  function tip(v) {
    var a = v.angle * Math.PI / 180;
    return [LONG + v.second * Math.cos(a), v.second * Math.sin(a)];
  }
  function arrow(p, q, colour, wide, t) {
    var dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy), h, x, y;
    if (l < 3) return "";
    h = Math.min(13, 0.6 * l); dx /= l; dy /= l; x = q[0] - h * dx; y = q[1] - h * dy;
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '" stroke="' + colour +
      '" stroke-width="' + wide + '"/><polygon fill="' + colour + '" points="' + t.f2(q[0]) + "," + t.f2(q[1]) + " " +
      t.f2(x - 0.55 * h * dy) + "," + t.f2(y + 0.55 * h * dx) + " " + t.f2(x + 0.55 * h * dy) + "," + t.f2(y - 0.55 * h * dx) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "angle" },
    model: function (v) {
      var p = tip(v), a = v.angle % 360;
      return { sum: Math.round(1000 * Math.hypot(p[0], p[1])) / 1000, plain: LONG + v.second,
        say: a === 0 ? "same" : a === 180 ? "against" : "shorter" };
    },
    draw: function (v, m, t) {
      var p = tip(v), o = [X0, Y0], mid = [X0 + K * LONG, Y0], end = [X0 + K * p[0], Y0 - K * p[1]];
      var low = v.angle % 180 === 0 ? 12 : 0;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        '<circle cx="' + mid[0] + '" cy="' + mid[1] + '" r="' + K * v.second + '" fill="none" stroke="#8A8F98" stroke-dasharray="4 5"/>' +
        arrow(o, mid, "#2F6690", 4, t) + arrow(mid, end, "#B3471B", 4, t) +
        arrow([o[0], o[1] + low], [end[0], end[1] + low], "#0F6868", 6, t);
    },
  };
})());
