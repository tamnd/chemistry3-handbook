/* A1, chapter 4: a strong and a weak acid that get thinner. The strong one has h = c + Kw/h, a square; the weak one is found
   by halving. The still picture is figs/A1/a1-04-thinner-and-thinner.py. */
chbFigure("thinner-and-thinner", (function () {
  var W = 420, H = 262, X0 = 44, X1 = 404, Y0 = 212, Y1 = 20, KW = 1e-14;

  function strong(c) { return -Math.log((c + Math.sqrt(c * c + 4 * KW)) / 2) / Math.LN10; }
  function weak(pk, c) {
    var ka = Math.pow(10, -pk), lo = -2, hi = 16, mid, h, k;
    for (k = 0; k < 60; k++) {
      mid = (lo + hi) / 2; h = Math.pow(10, -mid);
      if (h - KW / h - c * ka / (h + ka) > 0) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.pow(10, -v.x), a = strong(c), b = weak(v.pk, c);
      var water = 100 * KW * Math.pow(10, 2 * b);             // Kw/h over h: the oxonium ions whose partner is hydroxide
      return { strong: a, weak: b, water: water, say: water > 50 ? "water" : b - a < 0.05 ? "same" : "apart" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function X(x) { return X0 + (X1 - X0) * x / 10; }
      function Y(p) { return Y0 - (Y0 - Y1) * p / 8; }
      function curve(f, colour, dash) {
        var d = "", i;
        for (i = 0; i <= 100; i++) d += (i ? "L" : "M") + t.f2(X(i / 10)) + " " + t.f2(Y(Math.max(0, f(Math.pow(10, -i / 10)))));
        out.push('<path fill="none" stroke="' + colour + '" stroke-width="2.2"' + (dash ? ' stroke-dasharray="6 4"' : "") + ' d="' + d + '"/>');
      }
      for (k = 0; k <= 10; k += 2) {
        out.push('<line class="grid" x1="' + X(k) + '" x2="' + X(k) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + X(k) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' +
          (k ? '10<tspan dy="-5" font-size="75%">\u2212' + k + "</tspan>" : "1") + "</text>");
      }
      for (k = 0; k <= 8; k += 2) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(k) + '" y2="' + Y(k) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + (Y(k) + 4) + '" text-anchor="end">' + k + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(7) + '" y2="' + Y(7) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + (Y(7) + 4) + '" text-anchor="end">7</text>');
      out.push('<text class="lab" x="8" y="14">pH</text><text class="lab" x="' + X1 + '" y="' + (Y0 + 40) + '" text-anchor="end">mol/L</text>');
      curve(strong, "#B45309", true);
      curve(function (c) { return weak(v.pk, c); }, "#1D4ED8", false);
      out.push('<line class="ref" x1="' + t.f2(X(v.x)) + '" x2="' + t.f2(X(v.x)) + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push('<circle cx="' + t.f2(X(v.x)) + '" cy="' + t.f2(Y(Math.max(0, m.strong))) + '" r="6.5" fill="none" stroke="#B45309" stroke-width="2.2"/>');
      out.push('<circle cx="' + t.f2(X(v.x)) + '" cy="' + t.f2(Y(m.weak)) + '" r="4.2" fill="#1D4ED8"/>');
      return out.join("");
    },
  };
})());
