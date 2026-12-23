/* P3, chapter 11: ice and one brine, with their crossing at a strength that the reader chooses. See figure.yaml. */
chbFigure("p3-freeze-the-brine", (function () {
  var ICE = "#1D4ED8", WATER = "#0D7C72", BRINE = "#B45309", T0 = 273.15;
  /* mol in 1 kg of water, lowering for each mole in K */
  var SALT = [[0.1, 3.478], [0.2, 3.424], [0.4, 3.38], [0.7, 3.36], [1.0, 3.37], [2.0, 3.45], [3.0, 3.605], [4.0, 3.785], [5.2, 4.061]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function area(pts, hex, opacity) { return '<polygon points="' + way(pts) + '" fill="' + hex + '" fill-opacity="' + opacity + '"/>'; }
  function dot(p, r, hex) { return '<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }
  /* a frame: box in pixels, ranges and ticks [value, words] */
  function frame(l, r, t, b, xr, yr, xt, yt) {
    var g = { x: function (v) { return l + (r - l) * (v - xr[0]) / (xr[1] - xr[0]); }, y: function (v) { return b - (b - t) * (v - yr[0]) / (yr[1] - yr[0]); } }, out = "";
    yt.forEach(function (k) { out += '<line class="grid" x1="' + l + '" y1="' + f1(g.y(k[0])) + '" x2="' + r + '" y2="' + f1(g.y(k[0])) + '"/>' + text(l - 5, g.y(k[0]) + 4, k[1], 'text-anchor="end"'); });
    xt.forEach(function (k) { out += '<line class="axis" x1="' + f1(g.x(k[0])) + '" y1="' + b + '" x2="' + f1(g.x(k[0])) + '" y2="' + (b + 4) + '"/>' + text(g.x(k[0]), b + 16, k[1], 'text-anchor="middle"'); });
    g.at = function (p) { return [g.x(p[0]), g.y(p[1])]; };
    g.out = out + '<line class="axis" x1="' + l + '" y1="' + b + '" x2="' + r + '" y2="' + b + '"/><line class="axis" x1="' + l + '" y1="' + b + '" x2="' + l + '" y2="' + t + '"/>';
    return g;
  }
  /* how many kelvin a solution of m mol/kg freezes below pure water; the lowering for each mole is straight between two rows */
  function low(rows, m) {
    var i = 1, a, b;
    if (m <= rows[0][0]) return m * rows[0][1];
    while (i < rows.length - 1 && m > rows[i][0]) i += 1;
    a = rows[i - 1]; b = rows[i];
    return m * (a[1] + (m - a[0]) / (b[0] - a[0]) * (b[1] - a[1]));
  }
  /* pure water minus ice in J/mol */
  function gap(c) { var T = T0 + c; return 6008 * (1 - T / T0) + 38.07 * (T - T0 - T * Math.log(T / T0)); }
  function brine(c, f) { return gap(c) - (T0 + c) / (T0 + f) * gap(f); }
  return {
    view: "0 0 476 250",
    model: function (v) { var f = -low(SALT, v.b); return { f: f, d: brine(v.t, f), say: Math.abs(v.t - f) <= 0.3 ? "even" : v.t > f ? "melts" : "grows" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = frame(52, 356, 26, 208, [-20, 4], [-560, 430], [[-20, "−20"], [-15, "−15"], [-10, "−10"], [-5, "−5"], [0, "0"]], [[-400, "−400"], [-200, "−200"], [0, "0"], [200, "200"], [400, "400"]]), pure = [], salt = [], c, P = g.at([v.t, m.d]), O = g.at([v.t, 0]);
      for (c = -20; c <= 4; c += 1) { pure.push(g.at([c, gap(c)])); salt.push(g.at([c, brine(c, m.f)])); }
      var out = '<rect class="bg" x="0" y="0" width="476" height="250"/>' + g.out + path([g.at([-20, 0]), g.at([4, 0])], ICE, 3) + path(pure, WATER, 1.8, 'stroke-dasharray="5 3"') + path(salt, BRINE, 2.8) +
        path([[P[0], 26], [P[0], 208]], "#475569", 1, 'stroke-dasharray="2 3"') + path([O, P], m.d < 0 ? BRINE : ICE, 4) + dot(P, 5, BRINE) + dot(g.at([m.f, 0]), 4.5, "#111827") +
        text(8, 13, vi ? "μ của nước trừ μ của nước đá, J/mol" : "μ of water minus μ of ice, J/mol") + text(204, 246, vi ? "nhiệt độ, °C" : "temperature in °C", 'text-anchor="middle"') +
        text(362, g.y(0) + 4, vi ? "nước đá" : "ice", "", ICE) + path([[362, 36], [378, 36]], WATER, 1.8, 'stroke-dasharray="5 3"') + text(382, 40, vi ? "nước tinh khiết" : "pure water", "", WATER) +
        path([[362, 54], [378, 54]], BRINE, 2.8) + text(382, 58, vi ? "nước muối" : "water in brine", "", BRINE);
      /* a cup: the ice in it is large or small */
      var side = m.say === "melts" ? 20 : m.say === "grows" ? 44 : 32;
      out += area([[380, 208], [460, 208], [460, 160], [380, 160]], BRINE, 0.2) + path([[380, 146], [380, 208], [460, 208], [460, 146]], "#111827", 2.2) +
        '<rect x="' + f1(420 - side / 2) + '" y="' + f1(166 - side * 0.35) + '" width="' + side + '" height="' + f1(side * 0.85) + '" rx="4" fill="' + ICE + '" fill-opacity="0.3" stroke-width="1.4" style="' + ink("stroke", ICE) + '"/>';
      return out + text(420, 226, m.say === "melts" ? (vi ? "tan" : "melts") : m.say === "grows" ? (vi ? "lớn thêm" : "grows") : (vi ? "đứng yên" : "stays"), 'text-anchor="middle"');
    }
  };
})());
