/* O3, chapter 11: the flat cation C(CH3)3+ with an anion at the front and a water molecule at the back. The still picture is
   figs/O3/o3-11-front-is-covered.py. */
chbFigure("front-is-covered", (function () {
  var S = chbSpace, W = 420, H = 260, SCALE = 40, RIB = 1.46, WATER = 3, REACH = 3.2, ANION = "#BE123C", COMES = "#1D4ED8", CENTRE = "#0F766E";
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
      var shut = v.gap <= REACH ? 1 : 1 - Math.sqrt(1 - REACH * REACH / (v.gap * v.gap));
      var c = Math.sin(v.turn * Math.PI / 180) * Math.cos(v.tilt * Math.PI / 180), a = Math.acos(Math.max(-1, Math.min(1, c))) * 180 / Math.PI;
      return { covered: 100 * shut, angle: a, say: a < 30 ? "front" : a > 150 ? "back" : shut === 1 ? "shut" : shut > 0.2 ? "part" : "open" };
    },
    draw: function (v, m, t) {
      var mid = (v.gap - WATER) / 2, o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, out = [];
      // The middle of the whole picture stands in the middle of the page, so the anion can move off without a small drawing.
      var move = function (p) { return [p[0] + mid, p[1], p[2]]; }, at = function (p) { return S.place(move(p), o); };
      o.scale *= fit([[-v.gap, 0, 0, 1.0], [WATER, 0, 0, 0.6], [0, RIB, 0, 0.46], [0, -RIB, 0, 0.46], [0, 0, RIB, 0.46], [0, 0, -RIB, 0.46]].map(function (a) { return move(a).concat(a[3]); }), o, [206, 206, 126, 126]);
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
      out.push(ball(at([-v.gap, 0, 0]), 1.0, ANION, "X⁻", 0.8, "#FFFFFF", t, o.scale));
      out.push(ball(at([WATER, 0, 0]), 0.6, COMES, "H₂O", 0.66, "#FFFFFF", t, o.scale));
      var a = at([WATER - 0.7, 0, 0]), b = at([0.62, 0, 0]);
      out.push({ z: (a.z + b.z) / 2, svg: '<line class="stick" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" style="stroke-width:1.8;stroke-dasharray:4 4;stroke:' + COMES + '"/>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
