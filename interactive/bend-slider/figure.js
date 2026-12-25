/* O3, chapter 5: the bend of a pair that forms first, with its two straight ends. The still picture is
   figs/O3/o3-05-from-one-to-zero.py. */
chbFigure("bend-slider", (function () {
  var W = 420, H = 262, X0 = 40, X1 = 404, Y0 = 212, Y1 = 26, BM = 0.3, RM = 3.3;

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.K * v.b, o = 1 / (1 + x);
      return { rate: v.k * x * o, half: 1 / v.K, order: o, say: o > 0.8 ? "one" : o < 0.2 ? "zero" : "between" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "";
      function X(b) { return t.f2(X0 + (X1 - X0) * b / BM); }
      function Y(r) { return t.f2(Y0 - (Y0 - Y1) * r / RM); }
      function law(b) { return v.k * v.K * b / (1 + v.K * b); }
      for (k = 0; k <= 6; k++) {
        out.push('<line class="grid" x1="' + X(k / 20) + '" x2="' + X(k / 20) + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
        if (k % 2 === 0) out.push('<text class="num" x="' + X(k / 20) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + (k ? t.num(k / 20, 1) : "0") + "</text>");
      }
      for (k = 0; k <= 3; k++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(k) + '" y2="' + Y(k) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(+Y(k) + 4) + '" text-anchor="end">' + k + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(v.k) + '" y2="' + Y(v.k) + '" stroke="#6B7280" stroke-width="1.5" stroke-dasharray="6 4"/>');
      k = Math.min(BM, v.k / (v.k * v.K));
      out.push('<line x1="' + X(0) + '" y1="' + Y(0) + '" x2="' + X(k) + '" y2="' + Y(v.k * v.K * k) + '" stroke="#6B7280" stroke-width="1.5" stroke-dasharray="6 4"/>');
      for (k = 0; k <= 120; k++) d += (k ? "L" : "M") + X(BM * k / 120) + " " + Y(law(BM * k / 120));
      out.push('<path d="' + d + '" fill="none" stroke="#0F6868" stroke-width="2.4"/>');
      if (m.half <= BM) out.push('<line x1="' + X(m.half) + '" x2="' + X(m.half) + '" y1="' + Y(v.k / 2) + '" y2="' + Y0 + '" stroke="#B45309" stroke-width="1.5" stroke-dasharray="2 3"/><circle cx="' + X(m.half) + '" cy="' + Y(v.k / 2) + '" r="5.5" fill="none" stroke="#B45309" stroke-width="2.2"/>');
      out.push('<circle cx="' + X(v.b) + '" cy="' + Y(m.rate) + '" r="4.4" fill="#B91C1C"/>');
      out.push('<text class="lab" x="' + X0 + '" y="16">k<tspan dy="3" style="font-size:9px">obs</tspan><tspan dy="-3">, s⁻¹</tspan></text>');
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y0 + 40) + '" text-anchor="end">[B], mol/L</text>');
      return out.join("");
    },
  };
})());
