/* F7, chapter 13: a honeycomb and a copy of it that you slide; see figure.yaml. */
chbFigure("find-the-step", (function () {
  var W = 440, H = 290, A = 62, R3 = Math.sqrt(3);

  function arrow(p, q, colour, width, t) {                      // an arrow on the page, with its head
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 6 + 1.4 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 0.6 * L * Math.cos(a)) + '" y2="' + t.f2(q[1] - 0.6 * L * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"/>' +
      '<path fill="' + colour + '" d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.45) + "L" + back(-0.45) + 'Z"/>';
  }
  function end(v) { var a = v.way * Math.PI / 180; return [v.far / 100 * Math.cos(a), v.far / 100 * Math.sin(a)]; }
  function gap(p) {                                             // to the nearest middle of a cell; the length 1 is the step
    var least = 9, i, j;
    for (i = -4; i < 6; i++) for (j = -4; j < 6; j++) least = Math.min(least, Math.hypot(p[0] - i - j / 2, p[1] - j * R3 / 2));
    return least;
  }
  function comb(dx, dy, look, t) {                              // three walls for each cell
    var d = "", i, j, k, x, y;
    for (j = -4; j < 5; j++) {
      for (i = -7; i < 8; i++) {
        x = 220 + A * (i + (Math.abs(j) % 2) / 2 + dx);
        y = 145 - A * (j * R3 / 2 + dy);
        if (x < -A || x > W + A || y < -A || y > H + A) continue;
        for (k = 0; k < 4; k++) d += (k ? "L" : "M") + t.f2(x + A / R3 * Math.cos(Math.PI * (k / 3 + 1 / 6))) + " " + t.f2(y - A / R3 * Math.sin(Math.PI * (k / 3 + 1 / 6)));
      }
    }
    return '<path fill="none" ' + look + ' d="' + d + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = end(v), g = gap(p), half = Math.min(gap([p[0], p[1] - 1 / R3]), gap([p[0], p[1] + 1 / R3]));
      return { gap: 100 * g, say: v.far === 0 ? "start" : g < 0.012 ? "fits" : half < 0.012 ? "half" : "wrong" };
    },
    draw: function (v, m, t) {
      var p = end(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + comb(0, 0, 'stroke="#9CA3AF" stroke-width="5"', t) +
        comb(p[0], p[1], 'stroke="' + (m.say === "fits" ? "#15803D" : "#1D4ED8") + '" stroke-width="1.8"', t);
      return out + (v.far ? arrow([220, 145], [220 + A * p[0], 145 - A * p[1]], "#BE123C", 3, t) : "") + '<circle cx="220" cy="145" r="4" fill="#BE123C"/>';
    },
  };
})());
