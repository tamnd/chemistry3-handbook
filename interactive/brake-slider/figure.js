/* O3, chapter 5: the brake by chloride for four cations. The still picture is figs/O3/o3-05-brake-by-chloride.py. */
chbFigure("brake-slider", (function () {
  var W = 420, H = 262, X0 = 44, X1 = 404, Y0 = 212, Y1 = 26, HALF = [0.00345143739336, 0.00755092227665, 0.0610239056645, 2.12569034522];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = HALF[v.cation - 1], p = 100 / (1 + v.cl / h);
      return { left: p, half: h, say: v.cl === 0 ? "none" : p < 50 ? "strong" : p < 90 ? "part" : "weak" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, i, d;
      function X(c) { return t.f2(X0 + (X1 - X0) * c / 0.1); }
      function Y(p) { return t.f2(Y0 - (Y0 - Y1) * p / 105); }
      for (k = 0; k <= 5; k++) out.push('<line class="grid" x1="' + X(k / 50) + '" x2="' + X(k / 50) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + X(k / 50) + '" y="' + (Y0 + 18) + '" text-anchor="' + (k === 5 ? "end" : "middle") + '">' + (k ? t.num(k / 50, 2) : "0") + "</text>");
      for (k = 0; k <= 4; k++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(25 * k) + '" y2="' + Y(25 * k) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(+Y(25 * k) + 4) + '" text-anchor="end">' + 25 * k + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      for (i = 1; i <= 5; i++) {
        if (i === v.cation) continue;
        k = i === 5 ? v.cation : i;
        for (var j = 0, s = ""; j <= 150; j++) s += (j ? "L" : "M") + X(j / 1500) + " " + Y(100 / (1 + j / 1500 / HALF[k - 1]));
        out.push('<path d="' + s + '" fill="none" stroke="' + (i === 5 ? "#0F6868" : "#9CA3AF") + '" stroke-width="' + (i === 5 ? 2.6 : 1.3) + '"/>');
      }
      if (m.half <= 0.1) out.push('<line x1="' + X(m.half) + '" x2="' + X(m.half) + '" y1="' + Y(50) + '" y2="' + Y0 + '" stroke="#B45309" stroke-width="1.5" stroke-dasharray="2 3"/><circle cx="' + X(m.half) + '" cy="' + Y(50) + '" r="5.5" fill="none" stroke="#B45309" stroke-width="2.2"/>');
      out.push('<circle cx="' + X(v.cl) + '" cy="' + Y(m.left) + '" r="4.6" fill="#B91C1C"/>');
      out.push('<text class="lab" x="' + X0 + '" y="16">%</text><text class="lab" x="' + X1 + '" y="' + (Y0 + 40) + '" text-anchor="end">[Cl⁻], mol/L</text>');
      return out.join("");
    },
  };
})());
