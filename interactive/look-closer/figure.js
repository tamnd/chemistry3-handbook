/* P1, chapter 1: one walk of a grain in a plane, with a mark every 30 s, or more often. The walk has 100 kicks in each interval of
   30 s, and it is the walk of plane_walk() in figs/P1/_p1_01_walk.py: the same random numbers of Park and Miller. */
chbFigure("look-closer", (function () {
  var W = 400, H = 240, KICKS = 100, INTERVALS = 8, EVERY = [100, 50, 25, 20, 10, 5, 4, 2, 1], walk = [[0, 0]], n = 47;
  function next() { n = n * 48271 % 2147483647; return n / 2147483647; }
  for (var i = 0; i < KICKS * INTERVALS; i++) {
    var r = 6 / Math.sqrt(2 * KICKS) * Math.sqrt(-2 * Math.log(next())), a = 2 * Math.PI * next(), p = walk[i];
    walk.push([p[0] + r * Math.cos(a), p[1] + r * Math.sin(a)]);
  }
  var xs = walk.map(function (q) { return q[0]; }), ys = walk.map(function (q) { return q[1]; });
  var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys);
  var K = Math.min((W - 40) / (x1 - x0), (H - 60) / (y1 - y0));

  function seen(every) { return walk.filter(function (q, k) { return k % every === 0; }); }
  function way(points) {
    return points.reduce(function (s, q, k) {
      return k ? s + Math.sqrt(Math.pow(q[0] - points[k - 1][0], 2) + Math.pow(q[1] - points[k - 1][1], 2)) : 0;
    }, 0);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var every = EVERY[v.look - 1], points = seen(every);
      return { time: 30 * every / KICKS, marks: points.length, way: way(points), say: v.look === 1 ? "seldom" : v.look === EVERY.length ? "last" : "closer" };
    },
    draw: function (v, m, t) {
      var left = (W - K * (x1 - x0)) / 2;
      function at(q) { return [t.f2(left + K * (q[0] - x0)), t.f2(20 + K * (y1 - q[1]))]; }
      var points = seen(EVERY[v.look - 1]), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<path class="line" fill="none" style="stroke-width:' + (v.look > 5 ? 0.8 : 1.4) + '" d="M' + points.map(function (q) { return at(q).join(","); }).join(" L") + '"/>';
      seen(KICKS).forEach(function (q) { out += '<circle class="dot" r="3.2" cx="' + at(q)[0] + '" cy="' + at(q)[1] + '"/>'; });
      out += '<line class="axis" x1="20" x2="' + t.f2(20 + 5 * K) + '" y1="' + (H - 16) + '" y2="' + (H - 16) + '"/>';
      return out + '<text class="num" x="' + t.f2(26 + 5 * K) + '" y="' + (H - 12) + '">5 µm</text>';
    },
  };
})());
