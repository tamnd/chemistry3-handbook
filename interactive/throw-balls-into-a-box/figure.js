/* P6, chapter 10: discs at random places in a square box, and the share of 1000 throws in which no two overlap; see figure.yaml.
   The box and the disc have the sizes of the still picture: the side is 4.6 and the radius 0.26. */
chbFigure("throw-balls-into-a-box", (function () {
  var W = 440, H = 290, R = 0.26, SIDE = 4.6, U = 54, X0 = 16, Y0 = 20, TRIES = 1000, WAY = "#1D4ED8", RED = "#BE123C", kept = {};
  function chance(seed) {                                       // the small generator mulberry32
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var s = Math.imul(a ^ (a >>> 15), a | 1);
      s = (s + Math.imul(s ^ (s >>> 7), s | 61)) ^ s;
      return ((s ^ (s >>> 14)) >>> 0) / 4294967296;
    };
  }
  function places(n, go) {
    var next = chance(10000 * n + go), out = [], i, x;
    for (i = 0; i < n; i++) { x = R + (SIDE - 2 * R) * next(); out.push([x, R + (SIDE - 2 * R) * next()]); }
    return out;
  }
  function near(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1]) < 2 * R; }
  function overlaps(pts) { return pts.map(function (p, i) { return pts.some(function (q, j) { return i !== j && near(p, q); }); }); }
  function share(n) {
    if (kept[n] === undefined) {
      var go, good = 0;
      for (go = 1; go <= TRIES; go++) if (overlaps(places(n, go)).indexOf(true) < 0) good++;
      kept[n] = 100 * good / TRIES;
    }
    return kept[n];
  }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bad = overlaps(places(v.n, v.go)).filter(Boolean).length;
      return { bad: bad, share: share(v.n), say: bad ? "gone" : "counts" };
    },
    draw: function (v, m, t) {
      var pts = places(v.n, v.go), bad = overlaps(pts), vi = t.lang === "vi", X = 330, FOOT = 258, HIGH = 200, h = HIGH * m.share / 100;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><rect class="line" fill="none" x="' + X0 + '" y="' + Y0 + '" width="' + SIDE * U + '" height="' + SIDE * U + '"/>';
      pts.forEach(function (p, i) {
        var x = X0 + U * p[0], y = Y0 + U * p[1], c = bad[i] ? RED : WAY;
        out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + R * U + '" style="fill:' + c + ";fill-opacity:0.3;stroke:" + ink(c) + ';stroke-width:1.4"/>';
        if (bad[i]) out += '<path d="M' + t.f2(x - 5) + " " + t.f2(y - 5) + 'l10 10m0 -10l-10 10" style="fill:none;stroke:' + ink(c) + ';stroke-width:1.6"/>';
      });
      [0, 50, 100].forEach(function (s) { out += '<line class="axis" x1="' + (X - 4) + '" x2="' + X + '" y1="' + (FOOT - 2 * s) + '" y2="' + (FOOT - 2 * s) + '"/>' + text("num", X - 8, FOOT - 2 * s + 4, s, "end"); });
      out += '<line class="axis" x1="' + X + '" x2="' + X + '" y1="' + FOOT + '" y2="' + (FOOT - HIGH) + '"/><line class="axis" x1="' + X + '" x2="' + (X + 70) + '" y1="' + FOOT + '" y2="' + FOOT + '"/>';
      out += '<rect x="' + (X + 18) + '" y="' + t.f2(FOOT - h) + '" width="34" height="' + t.f2(h) + '" style="fill:' + WAY + ";fill-opacity:0.4;stroke:" + ink(WAY) + '"/>';
      out += text("lab", X + 25, 24, vi ? "lần ném hợp lệ, %" : "good throws, %") + text("num", X + 35, FOOT + 18, vi ? "1000 lần ném" : "of 1000 throws") + text("num", X0 + SIDE * U / 2, 284, vi ? "Mô phỏng" : "Simulated");
      return out;
    }
  };
})());
