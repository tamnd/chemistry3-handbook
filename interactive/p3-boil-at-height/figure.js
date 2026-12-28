/* P3, chapter 9: the pressure of the air at a height that the reader chooses, and the boiling point of water there. See figure.yaml. */
chbFigure("p3-boil-at-height", (function () {
  var AIR = "#1D4ED8", WATER = "#0D7C72", HOT = "#BE123C", ROCK = "#6B7280";
  /* T in K and the vapour pressure of water in bar */
  var LINE = [[323.15, 0.12352], [333.15, 0.19946], [343.15, 0.31201], [353.15, 0.47414], [363.15, 0.70182], [373.15, 1.0142], [383.15, 1.4338]];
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
  function air(h) { return 0.00133322368 * Math.exp(6.63268 - 0.1112 * h - 0.00149 * h * h); }
  function boil(p) {
    for (var i = 1; i < LINE.length - 1 && p > LINE[i][1];) i += 1;
    var a = LINE[i - 1], b = LINE[i], x = Math.log(p / a[1]) / Math.log(b[1] / a[1]);
    return 1 / (1 / a[0] + x * (1 / b[0] - 1 / a[0])) - 273.15;
  }
  /* the other way: the vapour pressure at c degrees Celsius */
  function vapour(c) {
    var T = c + 273.15, i = 1, a, b;
    while (i < LINE.length - 1 && T > LINE[i][0]) i += 1;
    a = LINE[i - 1]; b = LINE[i];
    return a[1] * Math.pow(b[1] / a[1], (1 / a[0] - 1 / T) / (1 / a[0] - 1 / b[0]));
  }
  function side(h) { return [30 + 78 * Math.pow(h / 8.85, 1.25), 214 - 178 * h / 8.85]; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 476 250",
    model: function (v) { var p = air(v.h); return { p: p, t: boil(p), say: v.h < 0.5 ? "sea" : v.h < 3.75 ? "city" : v.h < 7.5 ? "high" : "top" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", hill = [], k, at = side(Math.min(v.h, 8.85)), pts = [], out, g;
      for (k = 0; k <= 20; k++) hill.push(side(8.85 * k / 20));
      hill.push([150, 130], [166, 214]);
      if (v.h > 8.85) at = [108, 214 - 178 * v.h / 8.85];
      g = frame(206, 334, 26, 208, [60, 105], [0, 1.1], [[60, "60"], [70, "70"], [80, "80"], [90, "90"], [100, "100"]], [[0, "0"], [0.5, "0.5"], [1, "1.0"]]);
      for (k = 60; k <= 102; k += 2) pts.push(g.at([k, vapour(k)]));
      out = '<rect class="bg" x="0" y="0" width="476" height="250"/>' + area(hill, ROCK, 0.35) + path([[4, 214], [174, 214]], WATER, 2) + dot(at, 5, HOT) + text(at[0] + 9, at[1] - 5, v.h.toFixed(1) + " km", "", HOT) +
        g.out + path(pts, WATER, 2.4) + path([g.at([60, m.p]), g.at([m.t, m.p]), g.at([m.t, 0])], "#475569", 1, 'stroke-dasharray="4 3"') + dot(g.at([m.t, m.p]), 5, HOT) +
        text(178, 13, vi ? "áp suất, bar" : "pressure in bar") + text(270, 246, vi ? "nhiệt độ, °C" : "temperature in °C", 'text-anchor="middle"');
      /* the pot with its thermometer */
      out += area([[366, 196], [450, 196], [450, 132], [366, 132]], WATER, 0.25) + path([[366, 104], [366, 196], [450, 196], [450, 104]], "#111827", 2.4) + path([[366, 132], [450, 132]], WATER, 1.2);
      [[378, 186, 3], [392, 170, 5], [384, 150, 6], [404, 184, 3], [414, 158, 5], [420, 142, 6], [398, 141, 5]].forEach(function (b) { out += '<circle class="bg" cx="' + b[0] + '" cy="' + b[1] + '" r="' + b[2] + '" stroke-width="1.2" style="' + ink("stroke", WATER) + '"/>'; });
      k = 60 + 100 * (m.t - 60) / 45;
      out += '<rect class="bg" x="434" y="40" width="8" height="134" rx="4" stroke-width="1.2" style="' + ink("stroke", "#111827") + '"/>' + path([[438, 172], [438, 172 - k * 0.8]], HOT, 4) + dot([438, 174], 6.5, HOT);
      return decimals(out + text(428, 172 - k * 0.8 + 4, m.t.toFixed(0) + " °C", 'text-anchor="end"', HOT) + text(408, 220, vi ? "nồi nước đang sôi" : "the boiling pot", 'text-anchor="middle"'), t);
    }
  };
})());
