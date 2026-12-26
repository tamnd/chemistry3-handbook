/* F7, chapter 13: the corners of a floor of two rhombs, and a copy that slides to the best places; see figure.yaml. */
chbFigure("copy-that-never-fits", (function () {
  var W = 440, H = 330, A = 21, G = (1 + Math.sqrt(5)) / 2;
  var STOP = [[-0.951057, -0.309017], [-2.489898, 0.809017], [-3.077684, 0.0], [-4.979797, 0.0], [-8.05748, 0.0], [-13.037277, 0.0]];

  function arrow(p, q, colour, width, t) {                      // an arrow on the page, with its head
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 6 + 1.4 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 0.6 * L * Math.cos(a)) + '" y2="' + t.f2(q[1] - 0.6 * L * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"/>' +
      '<path fill="' + colour + '" d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.45) + "L" + back(-0.45) + 'Z"/>';
  }
  function floor() {                                            // ten half rhombs round one point, cut finer seven times; the corners in units of an edge
    var half = [], i, k, seen = {}, out = [], size = Math.pow(G, 7);
    function ray(d) { return [Math.cos(d * Math.PI / 180), Math.sin(d * Math.PI / 180)]; }
    function on(p, q, s) { return [p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])]; }
    for (i = 0; i < 10; i++) half.push(i % 2 ? [0, [0, 0], ray(36 * i - 18), ray(36 * i + 18)] : [0, [0, 0], ray(36 * i + 18), ray(36 * i - 18)]);
    for (k = 0; k < 7; k++) {
      var next = [];
      half.forEach(function (h) {
        var a = h[1], b = h[2], c = h[3], p, q;
        if (h[0] === 0) {
          p = on(a, b, 1 / G);
          next.push([0, c, p, b], [1, p, c, a]);
        } else {
          p = on(b, a, 1 / G);
          q = on(b, c, 1 / G);
          next.push([1, q, c, a], [1, p, q, b], [0, q, p, a]);
        }
      });
      half = next;
    }
    half.forEach(function (h) {
      [h[1], h[2], h[3]].forEach(function (p) {
        var x = size * p[0], y = size * p[1], name = Math.round(50 * x) + " " + Math.round(50 * y);
        if (Math.hypot(x, y) < 24 && !seen[name]) { seen[name] = 1; out.push([x, y]); }
      });
    });
    return out;
  }
  var ALL = floor(), GRID = {};
  ALL.forEach(function (p) { var n = Math.floor(p[0]) + " " + Math.floor(p[1]); (GRID[n] = GRID[n] || []).push(p); });
  function there(x, y) {                                        // is a corner within 0.02 edges of this place
    var i, j, a = Math.floor(x), b = Math.floor(y);
    for (i = a - 1; i < a + 2; i++) for (j = b - 1; j < b + 2; j++) if ((GRID[i + " " + j] || []).some(function (p) { return Math.hypot(p[0] - x, p[1] - y) < 0.02; })) return true;
    return false;
  }
  var CORE = ALL.filter(function (p) { return Math.hypot(p[0], p[1]) < 8; });
  function push(v) { var q = STOP[v.stop - 1]; return [q[0] * v.part / 100, q[1] * v.part / 100]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = push(v), n = CORE.filter(function (p) { return there(p[0] + q[0], p[1] + q[1]); }).length;
      return { far: Math.hypot(q[0], q[1]), fit: 100 * n / CORE.length, say: v.part === 0 ? "start" : v.part === 100 ? "best" : "way" };
    },
    draw: function (v, m, t) {
      var q = push(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function dot(x, y, look) {
        x = 220 + A * x;
        y = 165 - A * y;
        if (x > 8 && x < W - 8 && y > 8 && y < H - 8) out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" ' + look + "/>";
      }
      ALL.forEach(function (p) { dot(p[0], p[1], 'r="2.6" fill="#6B7280"'); });
      ALL.forEach(function (p) {                                 // the copy, pushed back by q, so that its corners p + q come to p
        var x = p[0] - q[0], y = p[1] - q[1];
        dot(x, y, there(x, y) ? 'r="3.6" fill="#15803D"' : 'r="3.4" fill="none" stroke="#1D4ED8" stroke-width="1.6"');
      });
      return out;
    },
  };
})());
