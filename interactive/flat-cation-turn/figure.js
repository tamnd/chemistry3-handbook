/* O1, chapter 8: the flat cation C(CH3)3+ with a water molecule on each side. The reader turns it and looks from the edge or from the face. */
chbFigure("flat-cation-turn", (function () {
  var S = chbSpace, W = 420, H = 250, SCALE = 46, COMES = "#1D4ED8", CENTRE = "#0F766E", RIB = 1.46, WATER = 2.6;
  function ball(p, r, fill, letter, size, ink, t, scale) {
    var q = scale * p.f * r, z = q * size;
    return { z: p.z, svg: '<circle class="atom" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(q) + '" fill="' + fill + '"/>' +
      '<text class="symbol" x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 0.36 * z) + '" font-size="' + t.f2(z) + '" fill="' + ink + '" text-anchor="middle">' + letter + "</text>" };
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
      var a = Math.asin(Math.abs(Math.sin(v.turn * Math.PI / 180) * Math.cos(v.tilt * Math.PI / 180))) * 180 / Math.PI;
      return { angle: a, say: a < 6 ? "edge" : a > 70 ? "face" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 - 4, scale: SCALE }, out = [];
      o.scale *= fit([[-WATER, 0, 0, 0.5], [WATER, 0, 0, 0.5]], o, [208, 208, 118, 126]);
      var at = function (p) { return S.place(p, o); };
      out.push(ball(at([0, 0, 0]), 0.4, CENTRE, "C⁺", 1.05, "#FFFFFF", t, o.scale));
      [90, 210, 330].forEach(function (a) {
        var d = [0, Math.sin(a * Math.PI / 180), Math.cos(a * Math.PI / 180)], i, u, w;
        out.push(ball(at(d.map(function (x) { return RIB * x; })), 0.46, "#FFFFFF", "CH₃", 0.72, "#1F2328", t, o.scale));
        for (i = 0; i < 2; i++) {                                        // two halves, so that each half is painted at its own depth
          u = at(d.map(function (x) { return (0.38 + 0.33 * i) * x; }));
          w = at(d.map(function (x) { return (0.71 + 0.33 * i) * x; }));
          out.push({ z: (u.z + w.z) / 2, svg: '<line class="stick" x1="' + t.f2(u.x) + '" y1="' + t.f2(u.y) + '" x2="' + t.f2(w.x) + '" y2="' + t.f2(w.y) + '" style="stroke-width:3.5;stroke-linecap:butt"/>' });
        }
      });
      [-1, 1].forEach(function (s) {
        out.push(ball(at([s * WATER, 0, 0]), 0.5, COMES, "H₂O", 0.72, "#FFFFFF", t, o.scale));
        var a = at([s * (WATER - 0.62), 0, 0]), b = at([s * 0.62, 0, 0]);
        out.push({ z: (a.z + b.z) / 2, svg: '<line class="stick" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" style="stroke-width:1.6;stroke-dasharray:4 4;stroke:' + COMES + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
