/* S14, chapter 3: the box of rock salt, with one kind of place in full colour at a time; the numbers are in figure.yaml. The still
   twin is figs/S14/s14-03-count-the-box.py. */
chbFigure("count-the-box", (function () {
  var S = chbSpace, W = 420, H = 290, PLUS = "#BE123C", MINUS = "#1D4ED8", PLACES = [], SHARES = [8, 2, 4, 1], SAY = ["corner", "face", "edge", "centre"];
  [-1, 0, 1].forEach(function (x) { [-1, 0, 1].forEach(function (y) { [-1, 0, 1].forEach(function (z) { PLACES.push([x, y, z]); }); }); });
  // how many of the three numbers are not zero: 3 a corner, 2 the middle of an edge, 1 the middle of a face, 0 the centre
  function kind(p) { return [4, 2, 3, 1][Math.abs(p[0]) + Math.abs(p[1]) + Math.abs(p[2])]; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var balls = PLACES.filter(function (p) { return kind(p) === v.place; }).length, boxes = SHARES[v.place - 1];
      return { balls: balls, boxes: boxes, own: balls / boxes, say: SAY[v.place - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 74 }, parts = [];
      PLACES.forEach(function (p) {
        if (kind(p) !== 1) return;
        [0, 1, 2].forEach(function (k) {
          if (p[k] !== -1) return;
          var q = p.slice(), a, b;
          q[k] = 1;
          a = S.place(p, o);
          b = S.place(q, o);
          parts.push({ z: -99, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="currentColor" stroke-width="1"/>' });
        });
      });
      PLACES.forEach(function (p) {
        var plus = kind(p) > 2, lit = kind(p) === v.place, a = S.place(p, o), r = o.scale * a.f * (plus ? 0.15 : 0.22), s = 0.45 * r;
        parts.push({ z: a.z, svg: '<g opacity="' + (lit ? 1 : 0.2) + '"><circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="' + (plus ? PLUS : MINUS) + '" stroke="#fff"/>' +
          '<line x1="' + t.f2(a.x - s) + '" x2="' + t.f2(a.x + s) + '" y1="' + t.f2(a.y) + '" y2="' + t.f2(a.y) + '" stroke="#fff" stroke-width="2"/>' +
          (plus ? '<line x1="' + t.f2(a.x) + '" x2="' + t.f2(a.x) + '" y1="' + t.f2(a.y - s) + '" y2="' + t.f2(a.y + s) + '" stroke="#fff" stroke-width="2"/>' : "") + "</g>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
