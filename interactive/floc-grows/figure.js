/* E2, chapter 9: twelve grains of clay that meet, without and with the salt; see figure.yaml. START holds the places of the grains
   before the first meeting, FLOC their places in the last floc, and MEET the pairs of grains that touch, one after the other. */
chbFigure("floc-grows", (function () {
  var W = 440, H = 274, R = 13, CLOUD = 22, N = 12;
  var START = [[92, 201], [311, 104], [145, 213], [290, 203], [162, 50], [112, 39], [379, 191], [375, 112], [39, 153], [310, 50], [26, 222], [233, 46]];
  var FLOC = [[0, 0], [13.5, -23.4], [40.5, -23.4], [54, -46.8], [40.5, -70.1], [13.5, -70.1], [0, -46.8], [-27, -46.8], [-13.5, -23.4], [-27, 0],
    [-40.5, 23.4], [-27, 46.8]];
  var MEET = [[0, 1], [6, 7], [4, 5], [10, 11], [2, 3], [8, 9], [1, 2], [9, 10], [5, 6], [3, 4], [7, 8]];
  var CLAY = "#C9A27E", EDGE = "#92400E", SALT = "#BE123C";

  /* the number of its piece for each grain, after n meetings */
  function pieces(n) {
    var g = START.map(function (p, i) { return i; });
    MEET.slice(0, n).forEach(function (m) {
      var a = g[m[0]], b = g[m[1]];
      g = g.map(function (k) { return k === b ? a : k; });
    });
    return g;
  }
  /* each piece lies around the mean of the places where its grains began */
  function joined(n) {
    var g = pieces(n);
    return START.map(function (p, i) {
      var x = 0, y = 0, k = 0;
      g.forEach(function (q, j) { if (q === g[i]) { x += START[j][0] - FLOC[j][0]; y += START[j][1] - FLOC[j][1]; k += 1; } });
      return [x / k + FLOC[i][0], y / k + FLOC[i][1]];
    });
  }
  /* without the salt: only the pair of this meeting has come near */
  function apart(n) {
    var out = START.slice(), a, b, d, u;
    if (n === 0) return out;
    a = START[MEET[n - 1][0]]; b = START[MEET[n - 1][1]];
    d = Math.hypot(b[0] - a[0], b[1] - a[1]); u = [(b[0] - a[0]) / d, (b[1] - a[1]) / d];
    out[MEET[n - 1][0]] = [(a[0] + b[0]) / 2 - 23 * u[0], (a[1] + b[1]) / 2 - 23 * u[1]];
    out[MEET[n - 1][1]] = [(a[0] + b[0]) / 2 + 23 * u[0], (a[1] + b[1]) / 2 + 23 * u[1]];
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = pieces(v.salt ? v.n : 0), size = {};
      g.forEach(function (k) { size[k] = (size[k] || 0) + 1; });
      var all = Object.keys(size).map(function (k) { return size[k]; });
      return { pieces: all.length, most: Math.max.apply(null, all), say: v.salt ? (v.n === 0 ? "ready" : v.n === N - 1 ? "one" : "grow") : v.n === 0 ? "still" : "part" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", at = v.salt ? joined(v.n) : apart(v.n), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect class="box" x="1" y="1" width="' + (W - 2) + '" height="248" rx="4" style="fill:color-mix(in srgb, #0369A1 16%, var(--paper, #ffffff))"/>');
      if (!v.salt) at.forEach(function (p) { out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + CLOUD + '" style="fill:' + SALT + ";fill-opacity:0.12;stroke:" + SALT + ';stroke-width:0.8;stroke-dasharray:2 3"/>'); });
      at.forEach(function (p, i) {
        var pts = [], k, a, r;
        for (k = 0; k < 7; k++) { a = 2 * Math.PI * (k + 0.37 * i) / 7; r = R * (0.93 + 0.07 * Math.cos(5 * k + 3 * i)); pts.push(t.f2(p[0] + r * Math.cos(a)) + "," + t.f2(p[1] + r * Math.sin(a))); }
        out.push('<polygon points="' + pts.join(" ") + '" style="fill:' + CLAY + ";stroke:" + EDGE + ';stroke-width:1.2"/>');
        for (k = 0; k < 6; k++) {
          a = 2 * Math.PI * (k + 0.25) / 6;
          out.push('<path d="M' + t.f2(p[0] + 7.5 * Math.cos(a) - 2) + " " + t.f2(p[1] + 7.5 * Math.sin(a)) + 'h4" style="stroke:#1a1a1a;stroke-width:1.2"/>');
        }
      });
      if (v.salt) at.forEach(function (p, i) {
        for (var k = 0; k < 2; k++) {
          var a = Math.PI * k + 0.9 * i, x = p[0] + 12 * Math.cos(a), y = p[1] + 12 * Math.sin(a);
          out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="4" style="fill:#ffffff;stroke:' + SALT + ';stroke-width:1.2"/><path d="M' + t.f2(x - 2.3) + " " + t.f2(y) + "h4.6M" + t.f2(x) + " " + t.f2(y - 2.3) + 'v4.6" style="stroke:' + SALT + ';stroke-width:1.1"/>');
        }
      });
      if (!v.salt && v.n > 0) MEET[v.n - 1].forEach(function (i, side) {                  // two arrows that lead away from each other
        var p = at[i], q = at[MEET[v.n - 1][1 - side]], u = [(p[0] - q[0]) / 46, (p[1] - q[1]) / 46], x = p[0] + 32 * u[0], y = p[1] + 32 * u[1];
        out.push('<path class="vel" style="fill:none" d="M' + t.f2(p[0] + 16 * u[0]) + " " + t.f2(p[1] + 16 * u[1]) + "L" + t.f2(x) + " " + t.f2(y) + "M" + t.f2(x - 5 * u[0] - 4 * u[1]) + " " + t.f2(y - 5 * u[1] + 4 * u[0]) +
          "L" + t.f2(x) + " " + t.f2(y) + "L" + t.f2(x - 5 * u[0] + 4 * u[1]) + " " + t.f2(y - 5 * u[1] - 4 * u[0]) + '"/>');
      });
      out.push('<text class="num" x="2" y="' + (H - 8) + '">' + (v.salt ? (vi ? "vòng tròn đỏ: ion của muối, điện tích 3+" : "red circles: ions of the salt, charge 3+")
        : (vi ? "vòng nét đứt: đám mây ion dương quanh mỗi hạt" : "dashed circles: the cloud of positive ions around each grain")) + "</text>");
      return out.join("");
    },
  };
})());
