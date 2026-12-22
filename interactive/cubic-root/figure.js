/* P2, chapter 8: the plus charge and the minus charge of a weak acid against the pH, both in powers of ten. The same
   graph as in figs/P2/p2-08-cubic-root.py. The pH where they are equal comes from halving, as in sims/P2/ph-solver. */
chbFigure("cubic-root", (function () {
  var W = 420, H = 260, X0 = 58, X1 = 390, Y0 = 215, Y1 = 22, KW = 1e-14;

  function minus(ph, ka, c) { var h = Math.pow(10, -ph); return KW / h + c * ka / (h + ka); }
  function crossing(ka, c) {
    var lo = -2, hi = 16, mid, k;
    for (k = 0; k < 80; k++) {
      mid = (lo + hi) / 2;
      if (Math.pow(10, -mid) > minus(mid, ka, c)) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ka = Math.pow(10, -v.pk), c = Math.pow(10, v.x), ph = crossing(ka, c), h = Math.pow(10, -ph);
      var short = (v.pk - v.x) / 2;
      return { ph: ph, split: 100 * ka / (h + ka), short: short,
        say: KW / h > 0.5 * h ? "water" : Math.abs(short - ph) < 0.05 ? "short" : "part" };
    },
    draw: function (v, m, t) {
      var ka = Math.pow(10, -v.pk), c = Math.pow(10, v.x), out = [], pts = [], k, y;
      function X(p) { return X0 + (X1 - X0) * p / 14; }
      function Y(l) { return Y1 - (Y0 - Y1) * l / 14; }
      function line(cls, x1, y1, x2, y2) {
        return '<line class="' + cls + '" x1="' + t.f2(x1) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '"/>';
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k <= 14; k += 2) {
        out.push(line("grid", X(k), Y0, X(k), Y1), '<text class="num" x="' + X(k) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>");
      }
      for (k = 0; k >= -12; k -= 4) {
        out.push(line("grid", X0, Y(k), X1, Y(k)), '<text class="num" x="' + (X0 - 6) + '" y="' + (Y(k) + 4) + '" text-anchor="end">' +
          (k ? '10<tspan dy="-5" font-size="75%">\u2212' + -k + "</tspan>" : "1") + "</text>");
      }
      out.push(line("axis", X0, Y0, X1 + 8, Y0), line("axis", X0, Y0, X0, Y1 - 8));
      out.push('<text class="lab" x="' + (X1 + 10) + '" y="' + (Y0 + 30) + '" text-anchor="end">pH</text>',
        '<text class="num" x="4" y="12">mol/L</text>');
      out.push('<path fill="none" stroke="#B3472F" stroke-width="2" d="M' + X(0) + " " + Y(0) + "L" + X(14) + " " + Y(-14) + '"/>');
      for (k = 0; k <= 280; k++) {
        y = Math.log(minus(k / 20, ka, c)) / Math.LN10;
        if (y <= 0.04 && y >= -14) pts.push(t.f2(X(k / 20)) + "," + t.f2(Y(y)));
      }
      out.push('<polyline fill="none" stroke="#2F5D9B" stroke-width="2" points="' + pts.join(" ") + '"/>');
      out.push('<text class="lab" x="' + X(11) + '" y="' + (Y(-11) - 8) + '">+</text>',
        '<text class="lab" x="' + X(9.4) + '" y="' + t.f2(Math.max(Y1 + 16, Y(Math.log(minus(9.4, ka, c)) / Math.LN10) - 8)) + '">\u2212</text>');
      out.push(line("ref", X(m.ph), Y0, X(m.ph), Y(-m.ph)), '<circle class="dot" cx="' + t.f2(X(m.ph)) + '" cy="' + t.f2(Y(-m.ph)) + '" r="5"/>');
      return out.join("");
    },
  };
})());
