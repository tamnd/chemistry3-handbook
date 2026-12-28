/* P5, chapter 8: the steps of iodine, and a line that the reader turns. The still picture is figs/P5/p5-08-step-against-number.py. */
chbFigure("step-against-number", (function () {
  var W = 460, H = 290, UPPER = "#7E22CE", REST = "#C2410C", BAND = 19689, ATOM = 7603, KJ = 0.01196266;
  var STEPS = [94.51, 92.33, 90.06, 87.7, 88.56, 79.45, 86.86, 74.15, 74.75, 78.8, 72.54, 73.11, 66.64, 70.67, 64.06, 64.49,
    57.7, 58.05, 54.74, 58.74, 47.99, 55.68, 44.77, 44.98, 45.19, 41.61, 41.79, 38.15, 38.3, 34.6, 34.72, 30.96];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, extra) {
    return "<line " + extra + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  function X(n) { return 44 + 6.1 * (n - 15); }
  function Y(s) { return 238 - 1.9 * s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0, square = 0, tilt = 0, n = STEPS.length, at = v.middle - 15.5 * v.fall, left = at * at / (2 * v.fall), say;
      STEPS.forEach(function (s, i) {
        var d = v.middle - v.fall * (i + 19 - 35) - s;
        sum += d; square += d * d; tilt += d * (i - 15.5);
      });
      sum = sum / n;
      tilt = tilt / (n * (n * n - 1) / 12);
      say = Math.abs(sum) > 1 ? (sum > 0 ? "high" : "low") : Math.abs(tilt) > 0.1 ? (tilt > 0 ? "flat" : "steep") : "good";
      return { miss: Math.sqrt(square / n), zero: 35 + v.middle / v.fall, left: left, bond: (BAND + left - ATOM) * KJ, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, at = v.middle - 15.5 * v.fall;
      function f(n) { return v.middle - v.fall * (n - 35); }
      out.push('<polygon points="' + X(50.5).toFixed(2) + "," + Y(0) + " " + X(m.zero).toFixed(2) + "," + Y(0) + " " + X(50.5).toFixed(2) + "," + Y(at).toFixed(2) + '" fill-opacity="0.45" ' + ink("fill", REST) + "/>");
      out.push(line(X(15), Y(0), X(81), Y(0), 'class="axis"'), line(X(15), Y(0), X(15), Y(110), 'class="axis"'));
      for (k = 20; k <= 80; k += 10) out.push(line(X(k), Y(0), X(k), Y(0) + 4, 'class="axis"'), text("num", X(k), Y(0) + 16, String(k)));
      for (k = 0; k <= 100; k += 20) out.push(line(X(15) - 4, Y(k), X(15), Y(k), 'class="axis"'), text("num", X(15) - 7, Y(k) + 4, String(k), "end"));
      out.push(line(X(15.5), Y(f(15.5)), X(50.5), Y(at), 'stroke-width="2" ' + ink("stroke", UPPER)));
      out.push(line(X(50.5), Y(at), X(m.zero), Y(0), 'stroke-width="2" stroke-dasharray="5 3" ' + ink("stroke", UPPER)));
      STEPS.forEach(function (s, i) { out.push('<circle class="dot" cx="' + X(i + 19).toFixed(2) + '" cy="' + Y(s).toFixed(2) + '" r="3"/>'); });
      out.push(text("lab", X(m.zero) + 2, Y(0) - 14, t.num(m.zero, 1), "start", ink("fill", UPPER)));
      out.push(text("lab", 70, 16, vi ? "bậc, cm⁻¹" : "step in cm⁻¹", "start"));
      out.push(text("lab", W - 8, 280, vi ? "số v′ của mức cao hơn trong hai mức" : "number v′ of the upper one of the two levels", "end"));
      out.push(text("lab", W - 8, 40, vi ? "điểm: đo ở 295 K" : "points: measured at 295 K", "end"));
      return out.join("");
    },
  };
})());
