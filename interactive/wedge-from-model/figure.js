/* F4, chapter 6: the clay model of L-alanine, to turn, and the wedge drawing of what the eye sees. The places are those of
   figs/F4/f4-06-page-through-two-bonds.py: unit vectors from the carbon, z toward the reader. */
chbFigure("wedge-from-model", (function () {
  var S = chbSpace, W = 440, H = 236, A = Math.sqrt(2 / 3), B = Math.sqrt(1 / 3), FLAT = 15;
  var BALLS = [
    { say: "red", vi: "đỏ", fill: "#C8403B", ink: "#FFFFFF", at: [-A, -B, 0], group: ["C", "OOH"] },
    { say: "black", vi: "đen", fill: "#3A3D42", ink: "#FFFFFF", at: [A, -B, 0], group: ["C", "H3"] },
    { say: "blue", vi: "xanh", fill: "#2F6BD0", ink: "#FFFFFF", at: [0, B, A], group: ["N", "H2"] },
    { say: "white", vi: "trắng", fill: "#FFFFFF", ink: "#1F2328", at: [0, B, -A], group: ["H", ""] }];

  /* the places on the page and the angle of each bond with the page, in degrees */
  function look(v) {
    return BALLS.map(function (b) {
      var q = S.place(b.at, { turn: v.turn, tilt: v.tilt, cx: 0, cy: 0, scale: 1 }, true);
      return { x: q.x, y: q.y, z: q.z, up: Math.asin(Math.max(-1, Math.min(1, q.z))) * 180 / Math.PI, ball: b };
    });
  }
  function small(s) { return s.replace(/(\d)/g, '<tspan dy="3" font-size="9">$1</tspan><tspan dy="-3">\u200b</tspan>'); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = look(v), near = 9, i, j;
      var to = p.filter(function (q) { return q.up > FLAT; }).length, away = p.filter(function (q) { return q.up < -FLAT; }).length;
      for (i = 0; i < 4; i++) for (j = 0; j < i; j++) near = Math.min(near, Math.hypot(p[i].x - p[j].x, p[i].y - p[j].y));
      var eye = p.some(function (q) { return Math.hypot(q.x, q.y) < 0.3; });
      return { to: to, away: away, flat: 4 - to - away,
        say: near < 0.4 || eye ? "hidden" : to === 1 && away === 1 ? "chosen" : "other" };
    },
    draw: function (v, m, t) {
      var p = look(v), vi = t.lang === "vi", s = 72, o = [112, 112], c = [330, 112], all = [];
      function ln(x1, y1, x2, y2, extra) {
        return '<line x1="' + t.f2(x1) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '" ' + extra + "/>";
      }
      all.push({ z: 0, svg: '<circle class="atom" cx="' + o[0] + '" cy="' + o[1] + '" r="20" fill="#B9BEC6"/>' });
      p.forEach(function (q) {
        var x = o[0] + s * q.x, y = o[1] + s * q.y, from = 0.27, end = 0.68;         /* the toothpick goes from ball to ball */
        all.push({ z: q.z / 2, svg: ln(o[0] + s * from * q.x, o[1] + s * from * q.y, o[0] + s * end * q.x, o[1] + s * end * q.y, 'stroke="#B08D57" stroke-width="3"') });
        all.push({ z: q.z + 0.001, svg: '<circle class="atom" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + t.f2(23 * (1 + 0.14 * q.z)) + '" fill="' + q.ball.fill +
          '"/><text x="' + t.f2(x) + '" y="' + t.f2(y + 4) + '" text-anchor="middle" font-size="11" fill="' + q.ball.ink + '">' + (vi ? q.ball.vi : q.ball.say) + "</text>" });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      p.slice().sort(function (a, b) { return a.z - b.z; }).forEach(function (q) {
        var far = Math.hypot(q.x, q.y), u = far < 1e-6 ? [0, 0] : [q.x / far, q.y / far], long = 0.62 * s + 0.5 * s * far * 0.8;
        var x = c[0] + long * u[0], y = c[1] + long * u[1], end = long - 11, n = [-u[1], u[0]], k, r, w;
        if (far > 0.02) {
          if (q.up > FLAT) {
            out += '<path fill="currentColor" d="M' + t.f2(c[0]) + " " + t.f2(c[1]) + "L" + t.f2(c[0] + end * u[0] + 5 * n[0]) + " " + t.f2(c[1] + end * u[1] + 5 * n[1]) +
              "L" + t.f2(c[0] + end * u[0] - 5 * n[0]) + " " + t.f2(c[1] + end * u[1] - 5 * n[1]) + 'Z"/>';
          } else if (q.up < -FLAT) {
            for (k = 1; k <= 9; k++) {
              r = end * k / 9; w = 0.6 + 4.6 * k / 9;
              out += ln(c[0] + r * u[0] + w * n[0], c[1] + r * u[1] + w * n[1], c[0] + r * u[0] - w * n[0], c[1] + r * u[1] - w * n[1], 'stroke="currentColor" stroke-width="1.5"');
            }
          } else out += ln(c[0], c[1], c[0] + end * u[0], c[1] + end * u[1], 'stroke="currentColor" stroke-width="1.8"');
        }
        var g = q.ball.group, left = u[0] < -0.35;
        /* the atom that holds the bond stands at the end of the line; on the left side the letters run the other way */
        if (left) out += '<text class="lab" style="font-size:14px" x="' + t.f2(x + 5) + '" y="' + t.f2(y + 5) + '" text-anchor="end">' + small(g[0] === "C" && g[1] === "OOH" ? "HOOC" : g[1] + g[0]) + "</text>";
        else out += '<text class="lab" style="font-size:14px" x="' + t.f2(x - 5) + '" y="' + t.f2(y + 5) + '">' + small(g[0] + g[1]) + "</text>";
      });
      return out + '<text class="num" x="' + o[0] + '" y="' + (H - 8) + '" text-anchor="middle">' + (vi ? "mô hình đất sét" : "the clay model") + '</text><text class="num" x="' + c[0] + '" y="' + (H - 8) +
        '" text-anchor="middle">' + (vi ? "hình vẽ của góc nhìn này" : "the drawing of this view") + "</text>";
    },
  };
})());
