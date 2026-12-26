/* F6, chapter 11: the cubes of 1916. Two chlorine atoms share an edge, two oxygen atoms share a face, and the pair can be pulled
   apart and turned. The still picture is f6-11-cubes-of-lewis. */
chbFigure("cubes-of-lewis", (function () {
  var S = chbSpace, BLUE = "#1D4ED8", GREEN = "#15803D", RED = "#B91C3C", ORANGE = "#B45309", GAP = 1.5, W = 440, H = 270;
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var own = 8 - v.pairs, closed = v.apart === 0;
      return { all: 2 * own, shared: closed ? 2 * v.pairs : 0, each: closed ? 8 : own, say: (closed ? "" : "open-") + (v.pairs === 1 ? "edge" : "face") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], edge = v.pairs === 1, d = GAP * v.apart / 100, closed = v.apart === 0;
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 134, scale: 27 }, mid = edge ? [1 + d / 2, 0, 1 + d / 2] : [1 + d / 2, 0, 0];
      function cube(sign, colour) {
        var c = mid.map(function (x) { return sign * x; }), at = [], i, j, k;
        function lost(p) {                                              // the corner that has no electron of its own
          var near = edge ? p[0] === -sign && p[2] === -sign : p[0] === -sign;
          return near && (edge ? p[1] === sign : p[1] * p[2] === sign);
        }
        function near(p) { return edge ? p[0] === -sign && p[2] === -sign : p[0] === -sign; }
        for (i = -1; i <= 1; i += 2) for (j = -1; j <= 1; j += 2) for (k = -1; k <= 1; k += 2) at.push([i, j, k]);
        at.forEach(function (p) {
          var q = S.place([c[0] + p[0], c[1] + p[1], c[2] + p[2]], o), miss = lost(p), red = closed && near(p);
          if (!(miss && closed)) out.push({ z: q.z + 0.05, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(5.6 * q.f) + '" ' +
            (miss ? 'fill="#fff" stroke-width="1.6" stroke="' + ORANGE + '"' : 'stroke-width="0.8" stroke="#fff" fill="' + (red ? RED : colour) + '"') + "/>" });
          at.forEach(function (r) {
            var diff = Math.abs(p[0] - r[0]) + Math.abs(p[1] - r[1]) + Math.abs(p[2] - r[2]), e;
            if (diff !== 2 || p[0] + p[1] + p[2] > r[0] + r[1] + r[2]) return;
            e = S.place([c[0] + r[0], c[1] + r[1], c[2] + r[2]], o);
            out.push({ z: (q.z + e.z) / 2 - 0.05, svg: '<line x1="' + t.f2(q.x) + '" y1="' + t.f2(q.y) + '" x2="' + t.f2(e.x) + '" y2="' + t.f2(e.y) + '" stroke-width="1.6" stroke="' + (closed && near(p) && near(r) ? RED : colour) + '" stroke-opacity="0.75"/>' });
          });
        });
      }
      function text(x, y, words, side, bold) { return '<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x + '" y="' + y + '">' + words + "</text>"; }
      cube(-1, BLUE); cube(1, GREEN);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + text(12, 20, edge ? "Cl + Cl" : "O + O", "start", true) +
        (closed ? '<circle cx="18" cy="257" r="5" fill="' + RED + '"/>' + text(28, 261, vi ? "dùng chung" : "shared", "start") :
          '<circle cx="18" cy="257" r="5" fill="#fff" stroke-width="1.6" stroke="' + ORANGE + '"/>' + text(28, 261, vi ? "chỗ trống" : "empty", "start"));
    }
  };
})());
