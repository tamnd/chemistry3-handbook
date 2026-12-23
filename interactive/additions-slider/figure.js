/* A1, chapter 11: additions of 0 to 4 mg/L to one soup. The soup has its own slope and, with the last slider, a signal of its
   own in each glass. The still picture is figs/A1/a1-11-additions-slider.py. */
chbFigure("additions-slider", (function () {
  var W = 420, H = 262, X0 = 16, X1 = 404, Y0 = 212, Y1 = 24;

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.b * v.c + v.up;
      return { zero: a, found: a / v.b, say: v.up > 0 ? "shift" : v.c === 0 ? "empty" : "same" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function X(x) { return X0 + (X1 - X0) * (x + 5) / 9.6; }
      function Y(a) { return Y0 - (Y0 - Y1) * a / 0.56; }
      for (k = -4; k <= 4; k++) out.push('<line class="grid" x1="' + t.f2(X(k)) + '" x2="' + t.f2(X(k)) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + t.f2(X(k)) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + (k < 0 ? "\u2212" + -k : k) + "</text>");
      for (k = 1; k <= 4; k++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(k / 10)) + '" y2="' + t.f2(Y(k / 10)) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + t.f2(X(0)) + '" x2="' + t.f2(X(0)) + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      if (m.found <= 5) out.push('<line x1="' + t.f2(X(-m.found)) + '" y1="' + Y0 + '" x2="' + t.f2(X(0)) + '" y2="' + t.f2(Y(m.zero)) + '" stroke="#B91C1C" stroke-width="1.6" stroke-dasharray="6 4"/>');
      else out.push('<line x1="' + X0 + '" y1="' + t.f2(Y(m.zero - 5 * v.b)) + '" x2="' + t.f2(X(0)) + '" y2="' + t.f2(Y(m.zero)) + '" stroke="#B91C1C" stroke-width="1.6" stroke-dasharray="6 4"/>');
      out.push('<line x1="' + t.f2(X(0)) + '" y1="' + t.f2(Y(m.zero)) + '" x2="' + t.f2(X(4.4)) + '" y2="' + t.f2(Y(m.zero + 4.4 * v.b)) + '" stroke="#B91C1C" stroke-width="2.2"/>');
      for (k = 0; k <= 4; k++) out.push('<circle cx="' + t.f2(X(k)) + '" cy="' + t.f2(Y(m.zero + k * v.b)) + '" r="4.2" fill="#B91C1C"/>');
      out.push('<line x1="' + t.f2(X(-v.c)) + '" x2="' + t.f2(X(-v.c)) + '" y1="' + (Y0 - 9) + '" y2="' + (Y0 + 5) + '" stroke="#6B7280" stroke-width="3"/>');
      if (m.found <= 5) out.push('<circle cx="' + t.f2(X(-m.found)) + '" cy="' + Y0 + '" r="6" fill="none" stroke="#B45309" stroke-width="2.4"/>');
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y0 + 40) + '" text-anchor="end">mg/L</text>');
      return out.join("");
    },
  };
})());
