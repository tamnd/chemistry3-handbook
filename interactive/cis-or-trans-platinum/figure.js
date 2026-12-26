/* I2, chapter 13: the two forms of the platinum square, to turn. The lengths are measured (232 and 204 pm), the right angles are ideal.
   The still picture is in figs/I2/i2-13-platinum.py. In space y is the way up. */
chbFigure("cis-or-trans-platinum", (function () {
  var S = chbSpace, W = 440, H = 270, CL = 2.32, N = 2.04, GREEN = "#15803D", BLUE = "#1D4ED8", RED = "#BE123C";
  function places(form) {                                               /* the four corners, 45 degrees off the upright line */
    var kinds = form === 1 ? ["Cl", "Cl", "N", "N"] : ["Cl", "N", "Cl", "N"];
    return kinds.map(function (k, i) {
      var a = (-45 + 90 * i) * Math.PI / 180, d = k === "Cl" ? CL : N;
      return { kind: k, at: [d * Math.cos(a), d * Math.sin(a), 0] };
    });
  }
  function apart(form, kind) {
    var p = places(form).filter(function (a) { return a.kind === kind; });
    return 100 * Math.hypot(p[0].at[0] - p[1].at[0], p[0].at[1] - p[1].at[1], p[0].at[2] - p[1].at[2]);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { cl: apart(v.form, "Cl"), n: apart(v.form, "N"), say: v.form === 1 ? "cis" : "trans" }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 138, scale: 40 }, all = [], mid = S.place([0, 0, 0], o), p = places(v.form), two;
      function ball(a, r, hue, fill, word, size) {
        r *= a.f;
        all.push({ z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="' + fill + '" stroke="' + hue + '" stroke-width="1.6"/><text x="' + t.f2(a.x) +
          '" y="' + t.f2(a.y + 0.36 * size) + '" text-anchor="middle" font-size="' + size + '" fill="#1F2328">' + word + "</text>" });
      }
      p.forEach(function (c) {
        var a = S.place(c.at, o), far = c.kind === "Cl" ? CL : N, b = S.place(c.at.map(function (x) { return x * 0.5 / far; }), o), e = S.place(c.at.map(function (x) { return x * (1 - 0.45 / far); }), o);
        all.push({ z: (b.z + e.z) / 2, svg: '<line x1="' + t.f2(b.x) + '" y1="' + t.f2(b.y) + '" x2="' + t.f2(e.x) + '" y2="' + t.f2(e.y) + '" stroke="currentColor" stroke-width="3"/>' });
        if (c.kind === "Cl") ball(a, 18, GREEN, "#C4DFCD", "Cl", 15);
        else ball(a, 18, BLUE, "#C6D2F5", 'NH<tspan dy="4" font-size="10">3</tspan>', 14);
      });
      ball(mid, 20, "#475569", "#CBD5E1", "Pt", 16);
      two = p.filter(function (c) { return c.kind === "Cl"; }).map(function (c) { return S.place(c.at, o); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><line x1="' + t.f2(two[0].x) + '" y1="' + t.f2(two[0].y) + '" x2="' + t.f2(two[1].x) + '" y2="' + t.f2(two[1].y) +
        '" stroke="' + RED + '" stroke-width="2" stroke-dasharray="5 4"/>' + S.paint(all) + '<text class="num" x="14" y="24">' + (v.form === 1 ? "cis" : "trans") + "</text>" +
        '<text class="num" x="' + (W - 14) + '" y="24" text-anchor="end">Cl ··· Cl ' + t.num(m.cl, 0) + " pm</text>";
    },
  };
})());
