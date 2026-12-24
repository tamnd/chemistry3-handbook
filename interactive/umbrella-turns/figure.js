/* O1, chapter 8: an oxygen atom comes to a CH3 group from the left and bromine leaves to the right. The three hydrogen atoms fold over by a simple rule. */
chbFigure("umbrella-turns", (function () {
  var S = chbSpace, W = 420, H = 270, SCALE = 44, COMES = "#1D4ED8", GOES = "#B45309", CENTRE = "#0F766E";
  function far(full, part) { return full + 0.6 * Math.log(1 / part); }
  function ball(p, r, fill, letter, ink, t, scale) {
    var q = scale * p.f * r;
    return { z: p.z, svg: '<circle class="atom" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(q) + '" fill="' + fill + '"/>' +
      '<text class="symbol" x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 0.38 * q) + '" font-size="' + t.f2(1.05 * q) + '" fill="' + ink + '" text-anchor="middle">' + letter + "</text>" };
  }
  // How much smaller the picture must be so that every ball stays inside. pts has [x, y, z, radius]; room has the free way left, right, up and down.
  function fit(pts, o, room) {
    return pts.reduce(function (s, a) {
      var p = S.place(a, o), r = o.scale * p.f * a[3], x = p.x - o.cx, y = p.y - o.cy;
      return Math.min(s, room[0] / Math.max(r - x, 1), room[1] / Math.max(r + x, 1), room[2] / Math.max(r - y, 1), room[3] / Math.max(r + y, 1));
    }, 1);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = v.part / 100;
      return { new: far(1.43, n), old: far(1.94, 1 - n), lean: Math.asin((2 * n - 1) / 3) * 180 / Math.PI, say: n < 0.49 ? "before" : n > 0.51 ? "after" : "top" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.part / 100, s = (2 * n - 1) / 3, rib = 1.09, out = [];
      var shift = (m.old - m.new) / 2;                                  // keeps the three partners in the middle of the page
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 92, scale: SCALE };
      o.scale *= fit([[-m.new - shift, 0, 0, 0.42], [m.old - shift, 0, 0, 0.5]], o, [208, 208, 89, 95]);
      var at = function (p) { return S.place([p[0] - shift, p[1], p[2]], o); };
      var c = at([0, 0, 0]), ox = at([-m.new, 0, 0]), br = at([m.old, 0, 0]);
      out.push(ball(c, 0.36, CENTRE, "C", "#FFFFFF", t, o.scale), ball(ox, 0.42, COMES, "O", "#FFFFFF", t, o.scale), ball(br, 0.5, GOES, "Br", "#FFFFFF", t, o.scale));
      // a stick from the skin of the carbon ball to the skin of the other one, in the direction d (length 1)
      var stick = function (d, from, to, dash) {
        var a = at(d.map(function (x) { return from * x; })), b = at(d.map(function (x) { return to * x; }));
        out.push({ z: (a.z + b.z) / 2, svg: '<line class="stick" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) +
          '" style="stroke-width:3.5;stroke-linecap:butt' + (dash ? ";stroke-dasharray:6 5" : "") + '"/>' });
      };
      [0, 120, 240].forEach(function (a) {
        var r = Math.sqrt(1 - s * s), d = [s, r * Math.cos(a * Math.PI / 180), r * Math.sin(a * Math.PI / 180)];
        out.push(ball(at(d.map(function (x) { return rib * x; })), 0.25, "#FFFFFF", "H", "#1F2328", t, o.scale));
        stick(d, 0.34, rib - 0.24);
      });
      if (n > 0.05) stick([-1, 0, 0], 0.34, m.new - 0.4, n < 0.95);
      if (n < 0.95) stick([1, 0, 0], 0.34, m.old - 0.48, n > 0.05);
      // the hill, drawn by hand: its height is not to scale
      var X = function (q) { return 90 + 240 * q; }, Y = function (q) { return 248 + 14 * q - 58 * Math.pow(Math.sin(Math.PI * q), 2) - 6 * q; }, line = [], i;
      for (i = 0; i <= 40; i++) line.push(t.f2(X(i / 40)) + "," + t.f2(Y(i / 40)));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) +
        '<polyline class="path" points="' + line.join(" ") + '"/><circle class="dot" cx="' + t.f2(X(n)) + '" cy="' + t.f2(Y(n)) + '" r="5"/>' +
        '<text class="lab" x="78" y="226" text-anchor="end">' + (vi ? "năng lượng" : "energy") + "</text>";
    },
  };
})());
