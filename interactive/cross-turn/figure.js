/* F1, chapter 8: the vector product of two arrows on a floor. In space x goes right, y goes up and z comes to the reader, so
   an angle from a to b that is positive turns b away from the reader. */
chbFigure("cross-turn", (function () {
  var S = chbSpace, W = 420, H = 300, A = 3, B = 2, FIRST = "#2F6690", SECOND = "#B3471B", SUM = "#0F6868";
  function arrow(p, q, colour, width, t) {
    var dx = q.x - p.x, dy = q.y - p.y, l = Math.hypot(dx, dy);
    if (l < 3) return "";
    dx /= l; dy /= l;
    var h = Math.min(10, 0.6 * l), x = q.x - h * dx, y = q.y - h * dy;
    return '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '" stroke="' + colour +
      '" stroke-width="' + width + '"/><polygon fill="' + colour + '" points="' + t.f2(q.x) + "," + t.f2(q.y) + " " +
      t.f2(x - 0.42 * h * dy) + "," + t.f2(y + 0.42 * h * dx) + " " + t.f2(x + 0.42 * h * dy) + "," + t.f2(y - 0.42 * h * dx) + '"/>';
  }
  function name(q, words, colour, dx, dy, t) {
    return '<text class="lab" x="' + t.f2(q.x + dx) + '" y="' + t.f2(q.y + dy) + '" text-anchor="middle" style="fill:' + colour +
      ';font-weight:bold">' + words + "</text>";
  }
  function clean(x) { return Math.abs(x) < 1e-9 ? 0 : Math.round(1000 * x) / 1000; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "angle" },
    model: function (v) {
      var r = v.angle * Math.PI / 180, area = clean(A * B * Math.sin(r));
      return { area: area, dot: clean(A * B * Math.cos(r)), say: area === 0 ? "line" : Math.abs(area) === A * B ? "right" : area > 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: 28, cx: W / 2, cy: 150, scale: 41 }, r = v.angle * Math.PI / 180;
      var at = function (p) { return S.place(p, o, true); };
      var a = [A, 0, 0], b = [B * Math.cos(r), 0, -B * Math.sin(r)], sum = [a[0] + b[0], 0, b[2]];
      var zero = at([0, 0, 0]), pa = at(a), pb = at(b), pc = at(sum), n = at([0, m.area / 2, 0]), floor = [], k;
      for (k = 0; k <= 48; k++) {
        var q = at([3.4 * Math.cos(k * Math.PI / 24), 0, 3.4 * Math.sin(k * Math.PI / 24)]);
        floor.push(t.f2(q.x) + "," + t.f2(q.y));
      }
      var upright = arrow(zero, n, SUM, 3.6, t), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      if (m.area < 0) out += upright;                      // below the floor: the floor covers it
      out += '<polygon class="axis" points="' + floor.join(" ") + '" fill="#9CA3AF" fill-opacity="0.12"/>';
      out += '<polygon points="' + [zero, pa, pc, pb].map(function (q) { return t.f2(q.x) + "," + t.f2(q.y); }).join(" ") +
        '" fill="#6B7280" fill-opacity="0.35"/>';
      out += arrow(zero, pa, FIRST, 2.6, t) + arrow(zero, pb, SECOND, 2.6, t);
      if (m.area > 0) out += upright;
      out += name(pa, "a", FIRST, 11, 4, t) + name(pb, "b", SECOND, pb.x < zero.x ? -11 : 11, 4, t);
      if (m.area) out += name(n, "a × b", SUM, 0, m.area > 0 ? -7 : 17, t);
      return out;
    },
  };
})());
