/* I3, chapter 14: the strength of a bond, its half-life at 37 degrees and the light that has enough energy; see figure.yaml. */
chbFigure("slide-the-strength", (function () {
  var W = 460, H = 320, X0 = 92, X1 = 440, Y0 = 232, Y1 = 44, GRAY = "#475569", RED = "#BE123C", BLUE = "#1D4ED8";
  var RT = 8.314462618 * 310.15 / 1000, RATE = 1.380649e-23 * 310.15 / 6.62607015e-34, PHOTON = 6.62607015e-34 * 2.99792458e8 * 6.02214076e23 * 1e6, YEAR = 365.25 * 86400;
  var MARKS = [[-6, "1 µs", "1 µs"], [0, "1 s", "1 s"], [Math.log10(86400), "1 day", "1 ngày"], [Math.log10(1000 * YEAR), "1000 years", "1000 năm"], [Math.log10(1e9 * YEAR), "10⁹ years", "10⁹ năm"]];
  var LIGHT = [[750, "#7C1512"], [700, "#A81F1C"], [650, "#D8302A"], [620, "#EE7A20"]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(p, q, hex, wide, dash) { return '<line x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + (dash ? ' stroke-dasharray="6 5"' : "") + "/>"; }
  function ball(p, r, hex) { return '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r + '" stroke="var(--paper, #fff)" stroke-width="1" ' + ink("fill", hex) + "/>"; }
  function x(e) { return X0 + (X1 - X0) * (e - 40) / 160; }
  function y(l) { return Y0 - (Y0 - Y1) * (l + 7) / 28.5; }
  function life(e) { return Math.log10(Math.LN2 / RATE) + e / RT / Math.LN10; }
  function words(l, vi) {
    var s = Math.pow(10, l), u = [[1, "s", "s"], [60, "min", "phút"], [3600, "h", "giờ"], [86400, "days", "ngày"], [YEAR, "years", "năm"]], k = 0, p;
    if (l < 0) {
      p = l < -3 ? [Math.pow(10, l + 6), "µs"] : [Math.pow(10, l + 3), "ms"];
      return p[0].toPrecision(2) + " " + p[1];
    }
    while (k < 4 && s >= u[k + 1][0]) k++;
    s = s / u[k][0];
    if (s >= 9950) { p = Math.floor(l - Math.log10(YEAR)); s = Math.pow(10, l - Math.log10(YEAR) - p); return s.toFixed(1) + " × 10" + String(p).split("").map(function (c) { return "⁰¹²³⁴⁵⁶⁷⁸⁹"[+c]; }).join("") + " " + u[4][vi ? 2 : 1]; }
    return (s >= 99.5 ? String(Math.round(s)) : s.toPrecision(2)) + " " + u[k][vi ? 2 : 1];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var l = life(v.strength); return { log: l, wave: PHOTON / v.strength, say: l < 0 ? "blink" : l < Math.log10(86400) ? "watch" : l < Math.log10(1000 * YEAR) ? "keep" : "stone" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = [x(v.strength), y(m.log)], k, side = p[0] > 270;
      function show(s) { return vi ? s.replace(".", ",") : s; }
      MARKS.forEach(function (a) { out += line([X0, y(a[0])], [X1, y(a[0])], "#CBD5E1", 1) + text(X0 - 6, y(a[0]) + 4, a[vi ? 2 : 1], "end"); });
      out += line([X0, Y0], [X1, Y0], GRAY, 1.5) + line([x(40), y(life(40))], [x(200), y(life(200))], GRAY, 2.5);
      for (k = 40; k <= 200; k += 40) out += line([x(k), Y0], [x(k), Y0 + 5], GRAY, 1.5) + text(x(k), Y0 + 20, String(k));
      out += text(10, 22, vi ? "Chu kì bán rã ở 37 °C" : "Half-life at 37 °C", "start") + text(X1, 268, vi ? "độ bền, kJ/mol" : "strength, kJ/mol", "end");
      out += '<rect x="' + X0 + '" y="280" width="' + (x(PHOTON / 750) - X0).toFixed(1) + '" height="14" fill-opacity="0.2" ' + ink("fill", GRAY) + "/>";
      LIGHT.forEach(function (a, i) {
        var from = x(PHOTON / a[0]), to = i + 1 < LIGHT.length ? x(PHOTON / LIGHT[i + 1][0]) : X1;
        out += '<rect x="' + from.toFixed(1) + '" y="280" width="' + (to - from).toFixed(1) + '" height="14" fill="' + a[1] + '"/>';
      });
      out += text(X0, 311, vi ? "ánh sáng không nhìn thấy" : "light that no eye sees", "start") + text(X1, 311, vi ? "nhìn thấy" : "visible", "end");
      out += line([p[0], p[1]], [p[0], 296], RED, 1.5, true) + ball(p, 7, RED);
      out += text(p[0] + (side ? -12 : 12), side ? p[1] - 10 : p[1] + 20, show(words(m.log, vi)), side ? "end" : "start", ' font-weight="bold"');
      return out;
    },
  };
})());
