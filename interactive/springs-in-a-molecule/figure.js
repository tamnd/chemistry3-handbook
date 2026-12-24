/* P4, chapter 9: N2O5 with its bonds as springs, to turn; the places of the atoms are those of figs/P4/_p4_09.py, from round lengths; see figure.yaml. */
chbFigure("springs-in-a-molecule", (function () {
  var S = chbSpace, W = 440, H = 270, C = [0, -0.2, 0];
  var ATOMS = [["O", 0, 0.869, 0], ["N", -1.244, 0.03, 0], ["O", -1.097, -1.025, 0.552], ["O", -2.167, 0.561, -0.552], ["N", 1.244, 0.03, 0], ["O", 2.167, 0.561, 0.552], ["O", 1.097, -1.025, -0.552]];
  var BONDS = [[0, 1], [0, 4], [1, 2], [1, 3], [4, 5], [4, 6]], U = [1.244, -0.839, 0].map(function (a) { return a / Math.hypot(1.244, 0.839); });

  // How much smaller the picture must be so that every ball stays inside. pts has [x, y, z, half width, half height] with the last two on the page; room has the free way left, right, up and down.
  function fit(pts, o, room) {
    return pts.reduce(function (s, a) {
      var p = S.place(a, o), x = p.x - o.cx, y = p.y - o.cy;
      return Math.min(s, (room[0] - a[3]) / Math.max(-x, 1), (room[1] - a[3]) / Math.max(x, 1), (room[2] - a[4]) / Math.max(-y, 1), (room[3] - a[4]) / Math.max(y, 1));
    }, 1);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.acos(Math.min(1, Math.abs(S.view(U, v.turn, v.tilt)[2]))) * 180 / Math.PI;
      return { angle: a, say: a <= 25 ? "along" : a >= 65 ? "side" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 128, scale: 62 }, all = [], at;
      o.scale *= fit(ATOMS.map(function (a) { return [a[1] - C[0], a[2] - C[1], a[3] - C[2], 16, 16]; }), o, [219, 219, 127, 120]);
      at = ATOMS.map(function (a) { return S.place([a[1] - C[0], a[2] - C[1], a[3] - C[2]], o); });
      ATOMS.forEach(function (a, i) {
        var p = at[i], n = a[0] === "N";
        all.push({ z: p.z, svg: '<circle r="15" fill="' + (n ? "#C3D0F7" : "#D6D9DE") + '" stroke="' + (n ? "#1D4ED8" : "#475569") + '" stroke-width="1.4" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '"/><text x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 5) +
          '" text-anchor="middle" font-size="15" fill="#1a1a1a">' + a[0] + "</text>" });
      });
      BONDS.forEach(function (b, k) {                           // a spring in the plane of the page, from circle to circle
        var p = at[b[0]], q = at[b[1]], dx = q.x - p.x, dy = q.y - p.y, l = Math.hypot(dx, dy) || 1, i, d = "", s, g, n = 12, e = 15.5 / l;
        if (l < 34) return;                                     // the two circles cover the spring
        for (i = 0; i <= n; i++) {
          s = e + (1 - 2 * e) * i / n;
          g = i === 0 || i === n ? 0 : (i % 2 ? 6 : -6);
          d += (i ? "L" : "M") + t.f2(p.x + dx * s - g * dy / l) + " " + t.f2(p.y + dy * s + g * dx / l);
        }
        all.push({ z: (p.z + q.z) / 2 - 0.01, svg: (k === 1 ? '<path fill="none" stroke="#BE123C" stroke-opacity="0.25" stroke-width="13" d="M' + t.f2(p.x + e * dx) + " " + t.f2(p.y + e * dy) + "L" + t.f2(q.x - e * dx) + " " + t.f2(q.y - e * dy) + '"/>' : "") +
          '<path fill="none" stroke="' + (k === 1 ? "#BE123C" : "#64748B") + '" stroke-width="' + (k === 1 ? 2.2 : 1.5) + '" d="' + d + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all) + '<text class="num" x="12" y="' + (H - 10) + '">' + (t.lang === "vi" ? "đỏ: liên kết sẽ mở ra" : "red: the bond that opens") + "</text>";
    },
  };
})());
