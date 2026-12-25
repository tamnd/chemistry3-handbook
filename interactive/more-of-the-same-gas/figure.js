/* P5, chapter 10: one line of carbon monoxide while more and more of the same gas stands in the light. */
chbFigure("more-of-the-same-gas", (function () {
  // The width by motion, the width for one kilopascal and the area for one kilopascal on 80 cm, in 1/cm: from figs/P5/_p5_10.py.
  var MOTION = 0.01483, GROWTH = 0.0012811, AREA = 0.000401, S = Math.sqrt(Math.log(2)), OLD = [5, 13, 27, 66];
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", X0 = 56, X1 = 524, Y0 = 232, Y1 = 40;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x1, y1, x2, y2, hex, wide, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function words(x, y, s, side, bold) { return '<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function path(points, hex, wide, dash) { return '<path fill="none" d="M' + points.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join("L") + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function say(v, digits, vi) { var s = v.toFixed(digits); return vi ? s.replace(".", ",") : s; }
  function shape(d, p) {
    var u = 2 * S * d / MOTION, y = S * GROWTH * p / MOTION, sum = 0, k, t;
    for (k = -300; k <= 300; k++) { t = k / 50; sum += Math.exp(-t * t) / (y * y + (u - t) * (u - t)); }
    return 2 * S / (MOTION * Math.sqrt(Math.PI)) * y / Math.PI * sum / 50;
  }
  function lost(d, p) { return 100 * (1 - Math.exp(-AREA * p * shape(d, p))); }
  function width(p) { var g = GROWTH * p; return 0.5346 * g + Math.sqrt(0.2166 * g * g + MOTION * MOTION); }
  function x(d) { return X0 + (X1 - X0) * (d + 0.3) / 0.6; }
  function y(a) { return Y0 - (Y0 - Y1) * a / 20; }
  function curve(p) { var a = [], k; for (k = -120; k <= 120; k++) { a.push([x(k / 400), y(lost(k / 400, p))]); } return a; }
  return {
    view: "0 0 540 290",
    model: function (v) {
      return { lost: lost(0, v.p), width: width(v.p), say: v.p <= 12 ? "deeper" : v.p <= 40 ? "corner" : v.p < 133 ? "wider" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], k;
      for (k = 0; k <= 4; k++) { out.push(line(X0, y(5 * k), X1, y(5 * k), GREY, 0.4), words(X0 - 8, y(5 * k) + 4, String(5 * k), "end")); }
      for (k = -3; k <= 3; k++) { out.push(line(x(k / 10), Y0, x(k / 10), Y0 + 5, GREY, 1.2), words(x(k / 10), Y0 + 19, (k ? say(k / 10, 1, vi) : "0").replace("-", "−"), "middle")); }
      out.push(line(X0, Y0, X1, Y0, GREY, 1.4), line(X0, Y0, X0, Y1, GREY, 1.4));
      out.push(words(14, 22, vi ? "phần ánh sáng bị mất, %" : "light that is missing, %", "start"));
      out.push(words(X1, 280, vi ? "khoảng cách tới giữa vạch, cm⁻¹" : "distance from the middle, cm⁻¹", "end"));
      OLD.forEach(function (p) { if (p < v.p) { out.push(path(curve(p), GREY, 1, true)); } });
      out.push(path(curve(v.p), ORANGE, 2.6));
      out.push(line(x(-0.3), y(m.lost), x(0), y(m.lost), BLUE, 1.2, true));
      out.push(words(X1, 58, say(v.p, 0, vi) + " kPa", "end", true));
      return out.join("");
    }
  };
})());
