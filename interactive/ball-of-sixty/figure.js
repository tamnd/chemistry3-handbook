/* F7, chapter 2: the ball of sixty carbon atoms, dark, that turns about one of its axes inside a pale copy that stays; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("ball-of-sixty", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var LIST = [["C", 0.725, 3.3272, -0.9979], ["C", 1.1731, 3.3272, 0.3812], ["C", -1.1731, 3.3272, 0.3812], ["C", 0, 3.3272, 1.2334], ["C", -0.725, 3.3272, -0.9979], ["C", 1.425, 2.5912, -1.9613], ["C", 2.5981, 1.8289, -1.5802], ["C", 1.425, 0.5955, -3.1948], ["C", 0.7, 1.8289, -2.9592], ["C", 2.5981, 0.5955, -2.3425], ["C", 2.3057, 2.5912, 0.7492], ["C", 3.0307, 1.8289, -0.2487], ["C", 3.0307, 0.5955, 1.747], ["C", 2.3057, 1.8289, 1.9826], ["C", 3.4788, 0.5955, 0.368], ["C", 0.725, -0.5955, -3.4222], ["C", -0.725, -0.5955, -3.4222], ["C", 1.1731, -1.8289, -2.8055], ["C", 0, -2.5912, -2.4244], ["C", -1.1731, -1.8289, -2.8055], ["C", 2.5981, -0.5955, 2.3425], ["C", 1.425, -0.5955, 3.1948], ["C", 2.5981, -1.8289, 1.5802], ["C", 1.425, -2.5912, 1.9613], ["C", 0.7, -1.8289, 2.9592], ["C", -2.3057, 2.5912, 0.7492], ["C", -2.3057, 1.8289, 1.9826], ["C", -3.0307, 1.8289, -0.2487], ["C", -3.0307, 0.5955, 1.747], ["C", -3.4788, 0.5955, 0.368], ["C", 0, 2.5912, 2.4244], ["C", 1.1731, 1.8289, 2.8055], ["C", 0.725, 0.5955, 3.4222], ["C", -1.1731, 1.8289, 2.8055], ["C", -0.725, 0.5955, 3.4222], ["C", -1.425, 2.5912, -1.9613], ["C", -0.7, 1.8289, -2.9592], ["C", -1.425, 0.5955, -3.1948], ["C", -2.5981, 1.8289, -1.5802], ["C", -2.5981, 0.5955, -2.3425], ["C", 3.0307, -0.5955, -1.747], ["C", 3.4788, -0.5955, -0.368], ["C", 2.3057, -1.8289, -1.9826], ["C", 3.0307, -1.8289, 0.2487], ["C", 2.3057, -2.5912, -0.7492], ["C", 0, -3.3272, -1.2334], ["C", 0.725, -3.3272, 0.9979], ["C", 1.1731, -3.3272, -0.3812], ["C", -0.725, -3.3272, 0.9979], ["C", -1.1731, -3.3272, -0.3812], ["C", -0.7, -1.8289, 2.9592], ["C", -2.5981, -0.5955, 2.3425], ["C", -1.425, -0.5955, 3.1948], ["C", -1.425, -2.5912, 1.9613], ["C", -2.5981, -1.8289, 1.5802], ["C", -2.3057, -1.8289, -1.9826], ["C", -3.4788, -0.5955, -0.368], ["C", -3.0307, -0.5955, -1.747], ["C", -2.3057, -2.5912, -0.7492], ["C", -3.0307, -1.8289, 0.2487]];
  var EDGES = [[0, 1], [0, 4], [0, 5], [1, 3], [1, 10], [2, 3], [2, 4], [2, 25], [3, 30], [4, 35], [5, 6], [5, 8], [6, 9], [6, 11], [7, 8], [7, 9], [7, 15], [8, 36], [9, 40], [10, 11], [10, 13], [11, 14], [12, 13], [12, 14], [12, 20], [13, 31], [14, 41], [15, 16], [15, 17], [16, 19], [16, 37], [17, 18], [17, 42], [18, 19], [18, 45], [19, 55], [20, 21], [20, 22], [21, 24], [21, 32], [22, 23], [22, 43], [23, 24], [23, 46], [24, 50], [25, 26], [25, 27], [26, 28], [26, 33], [27, 29], [27, 38], [28, 29], [28, 51], [29, 56], [30, 31], [30, 33], [31, 32], [32, 34], [33, 34], [34, 52], [35, 36], [35, 38], [36, 37], [37, 39], [38, 39], [39, 57], [40, 41], [40, 42], [41, 43], [42, 44], [43, 44], [44, 47], [45, 47], [45, 49], [46, 47], [46, 48], [48, 49], [48, 53], [49, 58], [50, 52], [50, 53], [51, 52], [51, 54], [53, 54], [54, 59], [55, 57], [55, 58], [56, 57], [56, 59], [58, 59]];
  var WAYS = [[0, 1, 0], [0.52573, 0.44721, -0.72361], [-0.52573, 0.44721, -0.72361], [0.85065, 0.44721, 0.27639], [-0.85065, 0.44721, 0.27639], [0, 0.44721, 0.89443], [1.37638, 1.89443, -0.44721], [0.52573, 1.44721, -0.72361]], ORDER = [5, 5, 5, 5, 5, 5, 3, 2];

  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
  }
  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  function wrong(old, f) {                                      // how many atoms come to a place where no atom of their kind was
    return old.filter(function (a) {
      var q = f(a.slice(1));
      return !old.some(function (b) { return b[0] === a[0] && Math.hypot(q[0] - b[1], q[1] - b[2], q[2] - b[3]) < 0.03; });
    }).length;
  }
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var miss = wrong(LIST, function (p) { return about(p, WAYS[v.pick - 1], v.by); });
      return { order: ORDER[v.pick - 1], miss: miss, say: v.by % 360 === 0 ? "start" : miss ? "wrong" : "move" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 26 }, w = WAYS[v.pick - 1], now = LIST.map(function (a) { return about(a.slice(1), w, v.by); });
      var pieces = axis(w, 4.6, m.order, o, t, false, BLUE);
      function edge(p, q, look) {
        var a = S.place(p, o), b = S.place(q, o);
        return { z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" };
      }
      EDGES.forEach(function (e) {
        var p = now[e[0]], q = now[e[1]], back = S.place(p, o).z + S.place(q, o).z < 0;
        pieces.push(edge(LIST[e[0]].slice(1), LIST[e[1]].slice(1), 'stroke="#CBD5E1" stroke-width="5"'), edge(p, q, back ? 'stroke="#94A3B8" stroke-width="1.2"' : 'stroke="#1F2937" stroke-width="2.4"'));
      });
      pieces.push(ring(now[0], 0.24, o, t, 'fill="#BE123C"'));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
