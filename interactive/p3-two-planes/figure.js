/* P3, chapter 9: the sheets of the potential of ice and of water, and the cut through them at a pressure that the reader slides. See figure.yaml. */
chbFigure("p3-two-planes", (function () {
  var ICE = "#1D4ED8", WATER = "#0D7C72", S = 22.0, DV = 0.163;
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
  function edge(p) { return -DV * (p - 1) / S; }
  function floor(T, p) { return [22 + 27 * (T + 4) + 62 * p / 400, 236 - 42 * p / 400]; }
  /* the height of a sheet over the floor: both fall with T and climb with p; the difference of the two is stretched */
  function sheet(T, p, ice) { var f = floor(T, p); return [f[0], f[1] - 105 + 6 * T - 22 * p / 400 - (ice ? 0.33 * (S * T + DV * (p - 1)) : 0)]; }
  function plate(ice, hex) { return area([sheet(-4, 1, ice), sheet(2, 1, ice), sheet(2, 400, ice), sheet(-4, 400, ice)], hex, 0.28); }
  return {
    view: "0 0 476 250",
    model: function (v) { return { Tm: edge(v.p), ice: 1.965 * (v.p - 1), water: 1.802 * (v.p - 1), say: v.p < 10 ? "start" : v.p < 140 ? "little" : "more" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = v.p, T = m.Tm, ice = vi ? "nước đá" : "ice", water = vi ? "nước lỏng" : "water", g = frame(300, 466, 26, 208, [-4, 2], [-100, 120], [[-4, "−4"], [-3, "−3"], [-2, "−2"], [-1, "−1"], [0, "0"], [1, "1"], [2, "2"]], [[-100, "−100"], [-50, "−50"], [0, "0"], [50, "50"], [100, "100"]]);
      function ice_at(x) { return S * x + DV * (p - 1); }
      return '<rect class="bg" x="0" y="0" width="476" height="250"/>' +
        area([floor(-4, 1), floor(edge(1), 1), floor(edge(400), 400), floor(-4, 400)], ICE, 0.16) + area([floor(edge(1), 1), floor(2, 1), floor(2, 400), floor(edge(400), 400)], WATER, 0.16) +
        path([floor(edge(1), 1), floor(edge(400), 400)], "#475569", 1.6) + plate(false, WATER) + plate(true, ICE) +
        path([floor(-4, p), floor(2, p)], "#475569", 1, 'stroke-dasharray="4 3"') + path([sheet(T, p, false), floor(T, p)], "#475569", 1, 'stroke-dasharray="4 3"') +
        path([sheet(-4, p, false), sheet(T, p, false)], WATER, 1.2) + path([sheet(T, p, true), sheet(2, p, true)], ICE, 1.2) + path([sheet(-4, p, true), sheet(T, p, true)], ICE, 3.4) + path([sheet(T, p, false), sheet(2, p, false)], WATER, 3.4) +
        dot(sheet(T, p, false), 4.5, "#111827") + dot(floor(T, p), 3.5, "#111827") + text(40, 248, ice, "", ICE) + text(130, 248, water, "", WATER) +
        g.out + path([g.at([-4, 0]), g.at([T, 0])], WATER, 1.2) + path([g.at([T, 0]), g.at([2, 0])], WATER, 3.4) + path([g.at([-4, ice_at(-4)]), g.at([T, 0])], ICE, 3.4) + path([g.at([T, 0]), g.at([2, Math.min(120, ice_at(2))])], ICE, 1.2) +
        dot(g.at([T, 0]), 4.5, "#111827") + text(g.x(1.1), g.y(0) + 17, water, 'text-anchor="middle"', WATER) + text(g.x(-3.3) + 8, g.y(ice_at(-3.3)) + 14, ice, "", ICE) +
        text(8, 13, (vi ? "hai tấm, lát cắt ở " : "two sheets, cut at ") + p + " bar") + text(262, 13, vi ? "lát cắt: μ trừ μ của nước lỏng, J/mol" : "the cut: μ minus μ of water, J/mol") +
        text(383, 246, vi ? "nhiệt độ, °C" : "temperature in °C", 'text-anchor="middle"');
    }
  };
})());
