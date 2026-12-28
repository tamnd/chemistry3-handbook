/* P3, chapter 9: the map of water with a point that the reader pushes, and the number of quantities that stay free. See figure.yaml. */
chbFigure("p3-phase-map", (function () {
  var ICE = "#1D4ED8", WATER = "#0D7C72", STEAM = "#B45309", FREE = "#1D4ED8";
  /* T in K and p in bar on the three borders */
  var DRY = [[212, 9.248e-06], [220, 2.6541e-05], [230, 8.9474e-05], [240, 0.00027267], [250, 0.00076013], [260, 0.001958], [268, 0.0039662], [273.16, 0.0061166]];
  var MELT = [[273.16, 0.00611657], [273.15, 1.01325], [273.12, 5.3862], [273.07, 12.094], [273.0, 21.453], [272.5, 87.262], [271, 274.94], [269, 506.63], [266, 824.03], [262, 1205.7], [258, 1552.1], [254, 1871.9]];
  var BOIL = [[273.16, 0.0061165], [283.15, 0.012282], [293.15, 0.023393], [313.15, 0.073849], [323.15, 0.12352], [343.15, 0.31201], [353.15, 0.47414], [373.15, 1.0142], [383.15, 1.4338], [403.15, 2.7028], [413.15, 3.6154], [433.15, 6.1823], [443.15, 7.9219], [453.15, 10.028], [475.0, 16.16], [485.0, 19.792], [505.0, 28.931], [515.0, 34.571], [535.0, 48.349], [545.0, 56.64], [565.0, 76.444], [575.0, 88.14], [595.0, 115.63], [605.0, 131.67], [625.0, 169.08], [635.0, 190.86], [647.1, 220.64]];
  var TC = 647.1, QC = Math.log10(220.64), Q3 = Math.log10(6.11657e-3);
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
  function lg(L) { return L.map(function (r) { return [r[0], Math.log10(r[1])]; }); }
  DRY = lg(DRY); MELT = lg(MELT); BOIL = lg(BOIL);
  /* the temperature of a border at the pressure 10^q, or null */
  function at(L, q) {
    for (var i = 1; i < L.length; i++) {
      var a = L[i - 1], b = L[i];
      if (a[1] <= q && q <= b[1]) return 1 / (1 / a[0] + (q - a[1]) / (b[1] - a[1]) * (1 / b[0] - 1 / a[0]));
    }
    return null;
  }
  function state(T, q) {
    if (Math.abs(T - 273.16) <= 5 && Math.abs(q - Q3) <= 0.12) return { F: 0, P: 3, t: 273.16, p: 6.11657e-3, say: "corner" };
    var lines = q < Q3 ? [DRY] : [MELT, BOIL];
    for (var i = 0; i < lines.length; i++) {
      var k = at(lines[i], q);
      if (k !== null && Math.abs(T - k) <= 5) return { F: 1, P: 2, t: k, p: Math.pow(10, q), say: "line" };
    }
    return { F: 2, P: 1, t: T, p: Math.pow(10, q), say: T > TC && q > QC ? "fluid" : "field" };
  }
  function arrow(a, b) {
    /* cut the arrow at the frame, along its own direction */
    var h = 1, dx = b[0] - a[0], dy = b[1] - a[1];
    if (b[0] > 366) h = Math.min(h, (366 - a[0]) / dx);
    if (b[0] < 58) h = Math.min(h, (58 - a[0]) / dx);
    if (b[1] > 208) h = Math.min(h, (208 - a[1]) / dy);
    if (b[1] < 22) h = Math.min(h, (22 - a[1]) / dy);
    if (h * Math.hypot(dx, dy) < 13) return "";
    b = [a[0] + h * dx, a[1] + h * dy];
    var d = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / d, (b[1] - a[1]) / d];
    return path([a, b], FREE, 2.2) + area([b, [b[0] - 8 * u[0] - 4 * u[1], b[1] - 8 * u[1] + 4 * u[0]], [b[0] - 8 * u[0] + 4 * u[1], b[1] - 8 * u[1] - 4 * u[0]]], FREE, 1);
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 476 250",
    model: function (v) { return state(v.T, v.q); },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = frame(58, 366, 22, 208, [200, 700], [-4, 3], [[200, "200"], [300, "300"], [400, "400"], [500, "500"], [600, "600"], [700, "700"]], [[-4, "0.0001"], [-2, "0.01"], [0, "1"], [2, "100"]]), q = Math.log10(m.p), P = g.at([m.t, q]), out, near, a, b, k;
      function pts(L) { return L.filter(function (r) { return r[1] <= 3 && r[1] >= -4; }).map(g.at); }
      var melt = pts(MELT), boil = pts(BOIL), dry = pts(DRY), end = [melt[melt.length - 1][0], 22];
      dry.unshift(g.at([at(DRY, -4) || 212, -4]));
      out = '<rect class="bg" x="0" y="0" width="476" height="250"/>' + area([[58, 208]].concat(dry, melt, [end, [58, 22]]), ICE, 0.16) + area(boil.concat([[g.x(TC), 22], end], melt.slice().reverse()), WATER, 0.16) +
        area(dry.concat(boil, [[g.x(TC), 22], [366, 22], [366, 208]]), STEAM, 0.14) + g.out;
      [dry, melt.concat([end]), boil].forEach(function (L) { out += path(L, "#111827", 2.2); });
      out += '<circle class="bg" cx="' + f1(g.x(TC)) + '" cy="' + f1(g.y(QC)) + '" r="3.5" stroke-width="1.4" style="' + ink("stroke", "#111827") + '"/>' +
        text(64, 112, vi ? "đá" : "ice", "", ICE) + text(168, 48, vi ? "lỏng" : "water", "", WATER) + text(272, 160, vi ? "hơi" : "vapour", "", STEAM);
      if (m.F === 2) {
        out += arrow(P, [P[0] + 26, P[1]]) + arrow(P, [P[0] - 26, P[1]]) + arrow(P, [P[0], P[1] - 26]) + arrow(P, [P[0], P[1] + 26]);
      } else if (m.F === 1) {
        near = q < Q3 ? DRY : Math.abs(at(MELT, q) - m.t) < 0.01 ? MELT : BOIL;
        k = [q - 0.25, q + 0.25].map(function (z) { var T = at(near, z); return T === null ? null : g.at([T, z]); });
        for (a = 0; a < 2; a++) if (k[a]) { b = Math.hypot(k[a][0] - P[0], k[a][1] - P[1]); out += arrow(P, [P[0] + 26 * (k[a][0] - P[0]) / b, P[1] + 26 * (k[a][1] - P[1]) / b]); }
      }
      out += dot(P, 6, "#BE123C") + text(8, 13, vi ? "áp suất, bar" : "pressure in bar") + text(212, 246, vi ? "nhiệt độ, K" : "temperature in K", 'text-anchor="middle"') + text(422, 44, vi ? "còn tự do" : "still free", 'text-anchor="middle"');
      [0, 1].forEach(function (i) { out += '<circle cx="' + (404 + 36 * i) + '" cy="72" r="13" stroke-width="1.6" fill="' + FREE + '" fill-opacity="' + (i < m.F ? 0.6 : 0) + '" style="' + ink("stroke", i < m.F ? FREE : "#6B7280") + '"/>'; });
      return decimals(out + '<text x="422" y="128" text-anchor="middle" style="font-size:26px;' + ink("fill", FREE) + '">' + m.F + "</text>", t);
    }
  };
})());
