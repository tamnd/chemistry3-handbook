/* S14, chapter 2: the ion in the middle of 27, and a test of its six nearest neighbours one after the other. The numbers are
   in figure.yaml. The still twin is figs/S14/s14-02-six-the-same.py. */
chbFigure("six-the-same", (function () {
  var S = chbSpace, W = 420, H = 290, NEAR = 564.02 / 2, PLUS = "#BE123C", MINUS = "#1D4ED8", MARK = "#0F6868";
  var SIX = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], PLACES = [];
  [-1, 0, 1].forEach(function (x) { [-1, 0, 1].forEach(function (y) { [-1, 0, 1].forEach(function (z) { PLACES.push([x, y, z]); }); }); });
  function far(p) { return p[0] * p[0] + p[1] * p[1] + p[2] * p[2]; }
  function line(a, b, more) {
    return '<line x1="' + a.x.toFixed(1) + '" y1="' + a.y.toFixed(1) + '" x2="' + b.x.toFixed(1) + '" y2="' + b.y.toFixed(1) + '" ' + more + "/>";
  }
  function same(p, q) { return p[0] === q[0] && p[1] === q[1] && p[2] === q[2]; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { r: v.test ? NEAR : 0, other: v.test ? 5 : 0, test: v.test, say: v.touch ? "touch" : v.test ? "tested" : "none" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 66 }, parts = [], strong = 'stroke-width="3.4" stroke="' + MARK + '" style="stroke:color-mix(in srgb, ' + MARK + ' 76%, var(--ink, #1a1a1a))"';
      PLACES.forEach(function (p, i) {
        PLACES.forEach(function (q, j) {
          if (j <= i || far([p[0] - q[0], p[1] - q[1], p[2] - q[2]]) !== 1) return;
          var a = S.place(p, o), b = S.place(q, o), end = far(p) ? p : q, hit = v.test && (!far(p) || !far(q)) && same(end, SIX[v.test - 1]);
          parts.push({ z: hit ? (a.z + b.z) / 2 : -99, svg: line(a, b, hit ? strong : 'class="grid"') });
        });
      });
      PLACES.forEach(function (p) {
        var n = far(p), plus = (n % 2 === 0) === (v.middle === 0), a = S.place(p, o), r = o.scale * a.f * (v.touch ? (plus ? 0.355 : 0.645) : (plus ? 0.2 : 0.29));
        var hit = v.test && same(p, SIX[v.test - 1]), pale = n > 1 && !v.touch, s = 0.45 * Math.min(r, 20), x = a.x, y = a.y;
        parts.push({ z: a.z, svg: '<g opacity="' + (pale ? 0.28 : 1) + '"><circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + t.f2(r) + '" fill="' + (plus ? PLUS : MINUS) +
          '" stroke="' + (hit ? "#F59E0B" : "#fff") + '" stroke-width="' + (hit ? 4 : 1) + '"/>' +
          '<line x1="' + t.f2(x - s) + '" x2="' + t.f2(x + s) + '" y1="' + t.f2(y) + '" y2="' + t.f2(y) + '" stroke="#fff" stroke-width="2"/>' +
          (plus ? '<line x1="' + t.f2(x) + '" x2="' + t.f2(x) + '" y1="' + t.f2(y - s) + '" y2="' + t.f2(y + s) + '" stroke="#fff" stroke-width="2"/>' : "") + "</g>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
