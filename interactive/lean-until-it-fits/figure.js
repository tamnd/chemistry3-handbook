/* M2, Chapter 13: one floor of the frame from above leans until four oxide ions touch the big ion; see figure.yaml. */
chbFigure("lean-until-it-fits", (function () {
  var W = 440, H = 360, D = 195.5, OX = 140, K = 0.3;           // D: from B to X in calcium titanate, OX: radius of oxide, K: units of the page in a picometre
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "radius" },
    model: function (v) {
      var L = v.radius + OX, s = Math.max(0, 2 - Math.pow(L / D, 2)), a = Math.asin(s) / 2;
      return { lean: a * 180 / Math.PI, link: 180 - 2 * a * 180 / Math.PI, near: D * Math.sqrt(2 - s), far: D * Math.sqrt(2 + s), say: s === 0 ? "large" : a < 0.175 ? "little" : "much" };
    },
    draw: function (v, m, t) {
      var a = m.lean * Math.PI / 180, step = 2 * D * K * Math.cos(a), out = "", balls = "", i, j;
      function tips(x, y, w) { return [0, 1, 2, 3].map(function (u) { var b = w + u * Math.PI / 2; return [x + D * K * Math.cos(b), y - D * K * Math.sin(b)]; }); }
      for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) {
        var x = 220 + (i - 1) * step, y = 180 + (j - 1) * step, p = tips(x, y, (i + j) % 2 ? -a : a);
        p.forEach(function (q, u) {
          var r = p[(u + 1) % 4];
          out += '<path d="M' + t.f2(x) + " " + t.f2(y) + "L" + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + t.f2(r[0]) + " " + t.f2(r[1]) + 'Z" fill="' + ["#9CC4C1", "#B4D2D0", "#85B5B1", "#A8CBC8"][u] + '" stroke="#0F6868" stroke-width="1.2"/>';
          balls += '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="6" fill="#C30503" stroke="#111827" stroke-width="0.8"/>';
        });
      }
      for (i = 0; i < 2; i++) for (j = 0; j < 2; j++) balls += '<circle cx="' + t.f2(220 + (i - 0.5) * step) + '" cy="' + t.f2(180 + (j - 0.5) * step) + '" r="' + t.f2(v.radius * K * 0.72) + '" fill="#F2B75B" fill-opacity="0.9" stroke="#92400E" stroke-width="1.5"/>';
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + out + balls;
    },
  };
})());
