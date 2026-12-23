/* A1, chapter 11: six glasses between a lowest and a highest one, and the band in which a sample is read back. The scatter is
   ten times the one of the example. The still picture is figs/A1/a1-11-place-the-points.py. */
chbFigure("place-the-points", (function () {
  var W = 420, H = 270, X0 = 44, X1 = 404, Y0 = 214, Y1 = 22, S = 0.012, B = 0.05, N = 6;

  function plan(v) {
    var mean = (v.lo + v.hi) / 2, sum = 0, xs = [], k, x;
    for (k = 0; k < N; k++) { x = v.lo + (v.hi - v.lo) * k / (N - 1); xs.push(x); sum += (x - mean) * (x - mean); }
    return { xs: xs, mean: mean, sum: sum };
  }
  function bar(p, c) { return S / B * Math.sqrt(1 + 1 / N + (c - p.mean) * (c - p.mean) / p.sum); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = plan(v), u = bar(p, v.c);
      return { u: u, share: 100 * u / v.c, say: v.c < v.lo || v.c > v.hi ? "outside" : 100 * u / v.c > 15 ? "thin" : "inside" };
    },
    draw: function (v, m, t) {
      var p = plan(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, up = "", down = "", c, y;
      function X(x) { return X0 + (X1 - X0) * x / 12; }
      function Y(a) { return Y0 - (Y0 - Y1) * a / 0.68; }
      for (k = 0; k <= 12; k += 2) out.push('<line class="grid" x1="' + X(k) + '" x2="' + X(k) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + X(k) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + k + "</text>");
      for (k = 0; k <= 6; k += 2) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(k / 10)) + '" y2="' + t.f2(Y(k / 10)) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(Y(k / 10) + 4) + '" text-anchor="end">' + (k ? t.num(k / 10, 1) : "0") + "</text>");
      for (k = 0; k <= 48; k++) {
        c = k / 4; y = B * c; up += (k ? "L" : "M") + t.f2(X(c)) + " " + t.f2(Math.max(4, Math.min(Y0, Y(y + B * bar(p, c)))));
        c = 12 - k / 4; y = B * c; down += "L" + t.f2(X(c)) + " " + t.f2(Math.max(4, Math.min(Y0, Y(y - B * bar(p, c)))));
      }
      out.push('<path fill="#1D4ED8" fill-opacity="0.18" d="' + up + down + 'Z"/>');
      out.push('<line x1="' + X(0) + '" y1="' + Y(0) + '" x2="' + X(12) + '" y2="' + t.f2(Y(0.6)) + '" stroke="#1D4ED8" stroke-width="1.6"/>');
      for (k = 0; k < N; k++) out.push('<circle cx="' + t.f2(X(p.xs[k])) + '" cy="' + t.f2(Y(B * p.xs[k])) + '" r="4.2" fill="#1D4ED8"/>');
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push('<path class="ref" fill="none" d="M' + X0 + " " + t.f2(Y(B * v.c)) + "L" + t.f2(X(v.c)) + " " + t.f2(Y(B * v.c)) + "L" + t.f2(X(v.c)) + " " + Y0 + '"/>');
      out.push('<line x1="' + t.f2(Math.max(X0, X(v.c - m.u))) + '" x2="' + t.f2(Math.min(W - 2, X(v.c + m.u))) + '" y1="' + Y0 + '" y2="' + Y0 + '" stroke="#B45309" stroke-width="7"/>');
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y0 + 40) + '" text-anchor="end">mg/L</text>');
      return out.join("");
    },
  };
})());
