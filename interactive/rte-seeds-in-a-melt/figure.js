/* M3, chapter 11: a bar of metal that gets solid between two cold walls: a skin, long grains, round grains in the middle. See figure.yaml. */
chbFigure("rte-seeds-in-a-melt", (function () {
  var W = 440, H = 300, S = 88, X = 48, Y = 24, WIDE = 3.9, HIGH = 3, LINE = "#374151", MELT = "#FBD9B8", WALL = "#1E3A5F";
  var SHADES = ["#D7DBE0", "#C3C9D1", "#E6E8EB", "#B3BAC4", "#CDD2D9", "#DEE1E5", "#BBC2CB"];
  // each grain: 0 skin, 1 long, 2 round, and then the places of its starts, from casting() in figs/M3/_m3_11.py
  var GRAINS = [
    [0,0.127,0.143], [0,0.143,0.398], [0,0.138,0.626], [0,0.072,0.805], [0,0.156,1.057], [0,0.153,1.226], [0,0.113,1.472], [0,0.12,1.741], [0,0.071,1.931],
    [0,0.095,2.243], [0,0.14,2.386], [0,0.143,2.615], [0,0.126,2.844], [0,0.3,0.158], [0,0.32,0.314], [0,0.391,0.621], [0,0.327,0.862], [0,0.35,1.06], [0,0.319,1.321],
    [0,0.364,1.555], [0,0.383,1.709], [0,0.334,1.925], [0,0.314,2.144], [0,0.328,2.437], [0,0.301,2.677], [0,0.332,2.866],
    [1,0.566,0.24,0.684,0.24,0.801,0.24,0.919,0.24,1.036,0.24,1.154,0.24,1.272,0.24], [1,0.566,0.627,0.684,0.627],
    [1,0.566,1.05,0.684,1.054,0.801,1.057,0.919,1.06,1.036,1.064,1.154,1.067,1.272,1.07],
    [1,0.566,1.468,0.684,1.47,0.801,1.472,0.919,1.474,1.036,1.475,1.154,1.477,1.272,1.479], [1,0.566,1.941,0.684,1.938],
    [1,0.566,2.349,0.684,2.349,0.801,2.35,0.919,2.35,1.036,2.351,1.154,2.351,1.272,2.352],
    [1,0.566,2.729,0.684,2.726,0.801,2.723,0.919,2.719,1.036,2.716,1.154,2.713,1.272,2.71], [0,3.814,0.168], [0,3.813,0.376], [0,3.745,0.629], [0,3.799,0.792],
    [0,3.782,1.071], [0,3.821,1.299], [0,3.757,1.543], [0,3.827,1.784], [0,3.822,1.945], [0,3.774,2.243], [0,3.799,2.474], [0,3.78,2.635], [0,3.801,2.85], [0,3.592,0.075],
    [0,3.536,0.404], [0,3.585,0.525], [0,3.509,0.812], [0,3.562,1.009], [0,3.545,1.308], [0,3.558,1.492], [0,3.595,1.781], [0,3.597,1.963], [0,3.522,2.152],
    [0,3.532,2.477], [0,3.541,2.69], [0,3.59,2.88], [1,3.334,0.197,3.216,0.199,3.099,0.201,2.981,0.204,2.864,0.206,2.746,0.209,2.628,0.211],
    [1,3.334,0.624,3.216,0.624,3.099,0.623], [1,3.334,1.117,3.216,1.121,3.099,1.124,2.981,1.127,2.864,1.131,2.746,1.134,2.628,1.137],
    [1,3.334,1.496,3.216,1.496,3.099,1.496,2.981,1.495,2.864,1.495,2.746,1.495,2.628,1.495], [1,],
    [1,3.334,2.337,3.216,2.335,3.099,2.332,2.981,2.33,2.864,2.327,2.746,2.325,2.628,2.322],
    [1,3.334,2.792,3.216,2.795,3.099,2.799,2.981,2.802,2.864,2.806,2.746,2.809,2.628,2.813], [2,1.932,1.972], [2,2.067,0.428], [2,1.605,1.124], [2,1.712,2.718]
  ];
  var CELLS = [];

  function clip(poly, a, b, c, tag) {                     // the part with a x + b y <= c; the third number of a corner names the neighbour behind the edge that begins there
    var out = [], i, p, q, u, v, w;
    for (i = 0; i < poly.length; i++) {
      p = poly[i];
      q = poly[(i + 1) % poly.length];
      u = a * p[0] + b * p[1] - c;
      v = a * q[0] + b * q[1] - c;
      if (u <= 0) out.push(p);
      if (u * v < 0) { w = u / (u - v); out.push([p[0] + w * (q[0] - p[0]), p[1] + w * (q[1] - p[1]), u < 0 ? tag : p[2]]); }
    }
    return out;
  }
  function area(p) {
    var s = 0, i, q;
    for (i = 0; i < p.length; i++) { q = p[(i + 1) % p.length]; s += p[i][0] * q[1] - q[0] * p[i][1]; }
    return Math.abs(s) / 2;
  }
  function cells() {
    var all = [], i, k;
    if (CELLS.length) return CELLS;
    GRAINS.forEach(function (g, n) { for (k = 1; k < g.length; k += 2) all.push([g[k], g[k + 1], n]); });
    for (i = 0; i < all.length; i++) {
      var a = all[i], p = [[0, 0, -1], [WIDE, 0, -1], [WIDE, HIGH, -1], [0, HIGH, -1]];
      all.forEach(function (b, j) { if (j !== i) p = clip(p, b[0] - a[0], b[1] - a[1], (b[0] * b[0] + b[1] * b[1] - a[0] * a[0] - a[1] * a[1]) / 2, b[2]); });
      CELLS.push({ x: a[0], y: a[1], grain: a[2], kind: GRAINS[a[2]][0], poly: p });
    }
    return CELLS;
  }
  function front(s) { return s > 9 ? WIDE : 1.45 * Math.sqrt(s / 8); }   // how far the solid has come from each wall, in units of the drawing
  function round(s) { return s > 9 ? WIDE : 0.16 * Math.max(0, s - 5); }
  function solid(s) {
    return cells().map(function (e) {
      var p = e.poly, j, a;
      if (e.kind === 2) {
        if (round(s) === 0) return { cell: e, poly: [] };
        for (j = 0; j < 40; j++) { a = Math.PI * j / 20; p = clip(p, Math.cos(a), Math.sin(a), round(s) + e.x * Math.cos(a) + e.y * Math.sin(a), -2); }
      } else p = e.x < WIDE / 2 ? clip(p, 1, 0, front(s), -2) : clip(p, -1, 0, front(s) - WIDE, -2);
      return { cell: e, poly: p };
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var full = 0, s = v.step;
      if (s > 0) solid(s).forEach(function (q) { if (q.poly.length > 2) full += area(q.poly); });
      return { share: 100 * full / (WIDE * HIGH), crust: 40 / WIDE * Math.min(1.45, front(s)), say: s === 0 ? "melt" : s < 2 ? "skin" : s < 6 ? "race" : s < 10 ? "middle" : "solid" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], lines = "", y = Y + S * HIGH;
      function px(q) { return t.f2(X + S * q[0]) + " " + t.f2(Y + S * (HIGH - q[1])); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X + '" y="' + Y + '" width="' + S * WIDE + '" height="' + S * HIGH + '" fill="' + MELT + '"/>');
      if (v.step > 0) solid(v.step).forEach(function (q) {
        var p = q.poly, i, shade = SHADES[q.cell.grain % 7];
        if (p.length < 3) return;
        out.push('<path d="M' + p.map(px).join("L") + 'Z" fill="' + shade + '" stroke="' + shade + '" stroke-width="0.6"/>');
        for (i = 0; i < p.length; i++) if (p[i][2] !== q.cell.grain && p[i][2] !== -1) lines += "M" + px(p[i]) + "L" + px(p[(i + 1) % p.length]);
      });
      if (lines) out.push('<path d="' + lines + '" fill="none" stroke="' + LINE + '" stroke-width="1.2" stroke-linecap="round"/>');
      out.push('<rect x="' + X + '" y="' + Y + '" width="' + S * WIDE + '" height="' + S * HIGH + '" fill="none" stroke="' + LINE + '" stroke-width="1.4"/>');
      out.push('<rect x="' + (X - 14) + '" y="' + Y + '" width="14" height="' + S * HIGH + '" fill="' + WALL + '"/>');
      out.push('<rect x="' + (X + S * WIDE) + '" y="' + Y + '" width="14" height="' + S * HIGH + '" fill="' + WALL + '"/>');
      out.push('<text class="lab" x="' + (X - 14) + '" y="17" text-anchor="start">' + (vi ? "thành lạnh" : "cold wall") + "</text>");
      out.push('<text class="lab" x="' + (X + S * WIDE + 14) + '" y="17" text-anchor="end">' + (vi ? "thành lạnh" : "cold wall") + "</text>");
      out.push('<text class="lab" x="' + (X + S * WIDE / 2) + '" y="17" text-anchor="middle">40 mm</text>');
      return out.join("");
    },
  };
})());
