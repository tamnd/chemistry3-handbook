/* I1, chapter 4: a chain of hydrogen fluoride that the reader turns, with the shared pairs or the hydrogen bonds in colour; the
   numbers are in figure.yaml. The still twin is figs/I1/i1-04-hydrogen-bond-3d.py. */
chbFigure("turn-the-chain-of-hf", (function () {
  var S = chbSpace, W = 420, H = 270, N = 5, PAIR = 0.95, GAP = 1.55, BLUE = "#1D4ED8", RED = "#BE123C", F = [], HY = [], i;
  for (i = 0; i < N; i++) {
    var up = i % 2 ? -0.5 : 0.5, x = (i - (N - 0.62) / 2) * (PAIR + GAP) * Math.sqrt(0.75), y = i % 2 ? 0.625 : -0.625;
    F.push([x, y, 0]);
    HY.push([x + PAIR * Math.sqrt(0.75), y + PAIR * up, 0]);
  }

  // Moves the picture, and makes it smaller when that is not enough, so that every ball stays inside. pts has [x, y, z, radius]; box has the left, right, upper and lower border.
  function fit(pts, o, box) {
    var q = pts.map(function (a) { var p = S.place(a, o), r = o.scale * p.f * a[3]; return [p.x - o.cx - r, p.y - o.cy - r, p.x - o.cx + r, p.y - o.cy + r]; });
    function end(k) { return (k < 2 ? Math.min : Math.max).apply(null, q.map(function (b) { return b[k]; })); }
    var s = Math.min(1, (box[1] - box[0]) / (end(2) - end(0)), (box[3] - box[2]) / (end(3) - end(1)));
    o.scale *= s;
    o.cx = Math.min(Math.max(o.cx, box[0] - s * end(0)), box[1] - s * end(2));
    o.cy = Math.min(Math.max(o.cy, box[2] - s * end(1)), box[3] - s * end(3));
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var pair = v.light === 1;
      return { length: pair ? 95 : 155, lines: pair ? N : N - 1, say: Math.abs(v.tilt) > 78 ? "edge" : pair ? "pair" : "bridge" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 37 }, parts = [], pair = v.light === 1;
      fit(F.map(function (p) { return p.concat(0.42); }).concat(HY.map(function (p) { return p.concat(0.27); })), o, [2, W - 2, 2, H - 2]);
      function part(p, q, s) { return [0, 1, 2].map(function (k) { return p[k] + s * (q[k] - p[k]); }); }
      function line(p, q, r, s, lit, colour, dash) {                   // from the skin of a ball with radius r to one with radius s
        var d = Math.hypot(q[0] - p[0], q[1] - p[1]), a = S.place(part(p, q, r / d), o), b = S.place(part(p, q, 1 - s / d), o);
        parts.push({ z: (a.z + b.z) / 2 - 0.01, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="' + (lit ? colour : "currentColor") +
          '" stroke-width="' + (lit ? 5 : 2) + '"' + (dash ? ' stroke-dasharray="6 5"' : "") + "/>" });
      }
      function ball(p, r, fill, name) {
        var a = S.place(p, o), k = o.scale * a.f * r;
        parts.push({ z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(k) + '" fill="' + fill + '" stroke="#1F2328"/><text x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 0.42 * k) +
          '" font-size="' + t.f2(1.2 * k) + '" text-anchor="middle" fill="#1F2328">' + name + "</text>" });
      }
      F.forEach(function (p, j) {
        line(p, HY[j], 0.42, 0.27, pair, RED, false);
        if (j + 1 < N) line(HY[j], F[j + 1], 0.27, 0.42, !pair, BLUE, true);
        ball(p, 0.42, "#B9DF8D", "F");
        ball(HY[j], 0.27, "#FFFFFF", "H");
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
