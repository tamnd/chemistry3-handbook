/* P6, chapter 14: points with random speeds, a line, and a counter; see figure.yaml. */
chbFigure("count-the-crossings", (function () {
  var W = 440, H = 270, WAY = "#1D4ED8", GREY = "#6B7280", ENERGY = "#BE123C", X0 = 20, X1 = 420, Y0 = 40, Y1 = 214;
  // the same numbers as in figs/P6/_p6_12.py: x -> 48271 x mod (2^31 - 1)
  function chances(seed) {
    var s = 7919 * seed, i;
    function next() { s = s * 48271 % 2147483647; return s / 2147483647; }
    for (i = 0; i < 10; i++) next();
    return next;
  }
  var next = chances(6), POINTS = [], i, x, lane, r;
  for (i = 0; i < 60; i++) {                                   // the place on a ring of 10 m, the lane, the speed at warmth 1
    x = 10 * next();
    lane = next();
    r = Math.sqrt(-2 * Math.log(next()));
    POINTS.push([x, lane, r * Math.cos(2 * Math.PI * next())]);
  }
  function crossed(p, v) {                                     // how often this point went over the line at 5 m to the right
    var end = p[0] + p[2] * Math.sqrt(v.warmth) * v.time;
    return p[2] > 0 ? Math.floor((end - 5) / 10) - Math.floor((p[0] - 5) / 10) : 0;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = 0, mean = v.crowd / 10 * Math.sqrt(v.warmth / (2 * Math.PI)) * v.time;
      POINTS.slice(0, v.crowd).forEach(function (p) { n += crossed(p, v); });
      return { count: n, expected: mean, say: mean < 6 ? "few" : Math.abs(n - mean) <= Math.sqrt(mean) ? "near" : "stray" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function text(x, y, s, more) { out += '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '"' + (more || "") + ">" + s + "</text>"; }
      POINTS.slice(0, v.crowd).forEach(function (p) {
        var speed = p[2] * Math.sqrt(v.warmth), at = p[0] + speed * v.time, n = crossed(p, v), col = n ? WAY : GREY;
        var x = X0 + (X1 - X0) * (at - 10 * Math.floor(at / 10)) / 10, y = Y0 + 10 + (Y1 - Y0 - 20) * p[1];
        var tip = Math.max(X0, Math.min(X1, x + 7 * speed));
        out += '<line x1="' + t.f2(x) + '" y1="' + t.f2(y) + '" x2="' + t.f2(tip) + '" y2="' + t.f2(y) + '" stroke="' + col + '" stroke-width="1.6"/>';
        out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="4.5" fill="' + (n ? WAY : "none") + '" stroke="' + col + '" stroke-width="1.6"/>';
      });
      out += '<rect x="' + X0 + '" y="' + Y0 + '" width="' + (X1 - X0) + '" height="' + (Y1 - Y0) + '" fill="none" stroke="currentColor" stroke-width="1.4"/>';
      out += '<line x1="220" y1="' + Y0 + '" x2="220" y2="' + Y1 + '" stroke="' + ENERGY + '" stroke-width="4"/>';
      text(X0, 26, (vi ? "sang phải: " : "to the right: ") + m.count);
      text(X1, 26, (vi ? "độ đông nhân tốc độ: " : "crowd times speed: ") + t.num(m.expected, 1), ' text-anchor="end"');
      text(X0, 234, vi ? "tô kín: đã vượt vạch sang phải" : "filled: has crossed to the right");
      text(X1, 234, vi ? "rỗng: chưa" : "open: has not", ' text-anchor="end"');
      text(X0, 256, vi ? "đường dài 10 m, vạch ở giữa; ra ở mép này thì vào ở mép kia" : "10 m of road, line in the middle; out at one edge is in at the other");
      return out;
    }
  };
})());
