/* A1, chapter 1: two hundred scoops of n beans, 20 of 100 dark; see figure.yaml. A small fixed random rule (Park and Miller) takes the
   beans, so the same n gives the same cloud. */
chbFigure("scoop-again", (function () {
  var W = 400, H = 230, X0 = 36, X1 = 392, Y0 = 200, Y1 = 26, TOP = 70, P = 0.2, GAMES = 200, DOT = "#1D4ED8", BAND = "#B45309";

  function Y(p) { return Y0 - (Y0 - Y1) * Math.min(p, TOP) / TOP; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function scoops(n) {
    var seed = 1955, out = [], g, k, dark;
    for (g = 0; g < GAMES; g++) {
      for (k = 0, dark = 0; k < n; k++) {
        seed = seed * 16807 % 2147483647;
        if (seed / 2147483647 < P) dark++;
      }
      out.push(100 * dark / n);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = scoops(v.n), mean = 0, sum = 0;
      all.forEach(function (x) { mean += x / GAMES; });
      all.forEach(function (x) { sum += (x - mean) * (x - mean); });
      return { rule: 100 * Math.sqrt(P * (1 - P) / v.n), seen: Math.sqrt(sum / (GAMES - 1)), say: v.n <= 30 ? "wide" : v.n < 250 ? "middle" : "narrow" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      out.push('<rect x="' + X0 + '" y="' + t.f2(Y(20 + m.rule)) + '" width="' + (X1 - X0) + '" height="' + t.f2(Y(20 - m.rule) - Y(20 + m.rule)) + '" fill="' + BAND + '" fill-opacity="0.2"/>');
      scoops(v.n).forEach(function (p, k) {
        out.push('<circle cx="' + t.f2(X0 + 5 + (X1 - X0 - 10) * k / (GAMES - 1)) + '" cy="' + t.f2(Y(p)) + '" r="1.9" style="' + ink("fill", DOT) + '"/>');
      });
      [0, 20, 40, 60].forEach(function (k) {
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + t.f2(Y(k)) + '" x2="' + X0 + '" y2="' + t.f2(Y(k)) + '"/>');
        out.push('<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(Y(k) + 4) + '" text-anchor="end">' + k + "</text>");
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + t.f2(Y(20)) + '" x2="' + X1 + '" y2="' + t.f2(Y(20)) + '" stroke-dasharray="5 4"/>');
      out.push('<text class="lab" x="8" y="16">' + (vi ? "hạt sẫm trong một gáo, %" : "dark beans in a scoop, %") + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="16" text-anchor="end" style="' + ink("fill", BAND) + '">20 ± ' + t.num(m.rule, 1) + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="220" text-anchor="end">' + (vi ? "gáo 1 đến gáo 200" : "scoop 1 to scoop 200") + "</text>");
      return out.join("");
    },
  };
})());
