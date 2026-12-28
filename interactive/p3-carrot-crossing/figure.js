/* P3, chapter 11: a stick of carrot in sugar water, and the direction of the water. See figure.yaml. */
chbFigure("p3-carrot-crossing", (function () {
  var CARROT = "#C2410C", WATER = "#0D7C72", SUGAR = "#BE123C", RT = 0.08314462618 * 293.15;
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
  function arrow(a, b) {
    var d = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / d, (b[1] - a[1]) / d];
    return path([a, [b[0] - 6 * u[0], b[1] - 6 * u[1]]], WATER, 3) + area([b, [b[0] - 10 * u[0] - 5 * u[1], b[1] - 10 * u[1] + 5 * u[0]], [b[0] - 10 * u[0] + 5 * u[1], b[1] - 10 * u[1] - 5 * u[0]]], WATER, 1);
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 476 250",
    model: function (v) { var d = v.i - v.c; return { w: 34 * d, p: RT * d, say: Math.abs(d) < 0.0099 ? "still" : d > 0 ? "into" : "leaves" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = frame(46, 268, 26, 208, [0, 0.6], [-15, 20], [[0, "0"], [0.2, "0.2"], [0.4, "0.4"], [0.6, "0.6"]], [[-10, "−10"], [0, "0"], [10, "10"], [20, "20"]]), out, k, x, far = 6 + 60 * Math.abs(v.i - v.c), fat = 14 + 0.45 * m.w, bow = v.c > v.i ? 60 * (v.c - v.i) : 0, top = [], low = [];
      out = '<rect class="bg" x="0" y="0" width="476" height="250"/>' + area([[46, 26], [268, 26], [268, g.y(0)], [46, g.y(0)]], WATER, 0.1) + area([[46, g.y(0)], [268, g.y(0)], [268, 208], [46, 208]], SUGAR, 0.1) + g.out +
        path([g.at([0, 0]), g.at([0.6, 0])], "#111827", 1.4) + path([g.at([0, 34 * v.i]), g.at([0.6, 34 * (v.i - 0.6)])], CARROT, 2.6) + dot(g.at([v.i, 0]), 4, "#111827") + dot(g.at([v.c, m.w]), 5.5, CARROT) +
        text(262, 40, vi ? "nước đi vào" : "water goes in", 'text-anchor="end"', WATER) + text(52, 200, vi ? "nước đi ra" : "water goes out", "", SUGAR) +
        text(8, 13, vi ? "thay đổi khối lượng, %" : "change of the mass in percent") + text(157, 246, vi ? "đường trong nước, mol/L" : "sugar in the water, mol/L", 'text-anchor="middle"');
      out += area([[300, 212], [464, 212], [464, 70], [300, 70]], v.c > 0 ? SUGAR : WATER, 0.08 + 0.3 * v.c) + path([[300, 44], [300, 212], [464, 212], [464, 44]], "#111827", 2.4);
      for (k = 0; k <= 12; k++) { x = 330 + 104 * k / 12; top.push([x, 146 - fat + bow * Math.pow((k - 6) / 6, 2)]); low.unshift([x, 146 + fat + bow * Math.pow((k - 6) / 6, 2)]); }
      out += '<polygon points="' + way(top.concat(low)) + '" fill="#F08A24" stroke-width="1.6" style="' + ink("stroke", CARROT) + '"/>';
      if (m.say !== "still") [348, 382, 416].forEach(function (x) { var u = 146 - fat + bow * Math.pow((x - 382) / 52, 2), a = [x, u - 8 - far], b = [x, u - 4]; out += m.say === "into" ? arrow(a, b) : arrow(b, a); });
      return decimals(out + text(382, 232, m.say === "into" ? (vi ? "cứng" : "stiff") : m.say === "leaves" ? (vi ? "mềm" : "soft") : (vi ? "như cũ" : "as before"), 'text-anchor="middle"', CARROT), t);
    }
  };
})());
