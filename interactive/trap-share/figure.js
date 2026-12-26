/* O3, chapter 5: a trap for a cation, the speed and the product. The still picture is figs/O3/o3-05-rate-same-product-new.py. */
chbFigure("trap-share", (function () {
  var W = 420, H = 262, X0 = 44, X1 = 404, Y0 = 212, Y1 = 26, HALF = 0.00755092227665;

  function speed(c, s) { return 1 + s * c; }
  function caught(c, s) { return (c / (HALF + c) + s * c) / speed(c, s); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { rate: 100 * speed(v.c, v.s), caught: 100 * caught(v.c, v.s), say: v.c === 0 ? "empty" : v.s > 0 ? "touched" : "hidden" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a = "", b = "", vi = t.lang === "vi";
      function X(c) { return t.f2(X0 + (X1 - X0) * c / 0.05); }
      function Y(p) { return t.f2(Y0 - (Y0 - Y1) * p / 210); }
      for (k = 0; k <= 5; k++) out.push('<line class="grid" x1="' + X(k / 100) + '" x2="' + X(k / 100) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + X(k / 100) + '" y="' + (Y0 + 18) + '" text-anchor="' + (k === 5 ? "end" : "middle") + '">' + (k ? t.num(k / 100, 2) : "0") + "</text>");
      for (k = 0; k <= 4; k++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(50 * k) + '" y2="' + Y(50 * k) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(+Y(50 * k) + 4) + '" text-anchor="end">' + 50 * k + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      for (k = 0; k <= 100; k++) {
        a += (k ? "L" : "M") + X(k / 2000) + " " + Y(100 * speed(k / 2000, v.s));
        b += (k ? "L" : "M") + X(k / 2000) + " " + Y(100 * caught(k / 2000, v.s));
      }
      out.push('<path d="' + a + '" fill="none" stroke="#4C5FA8" stroke-width="2.6"/><path d="' + b + '" fill="none" stroke="#B45309" stroke-width="2.6" stroke-dasharray="7 4"/>');
      out.push('<circle cx="' + X(v.c) + '" cy="' + Y(m.rate) + '" r="4.6" fill="#4C5FA8"/><circle cx="' + X(v.c) + '" cy="' + Y(m.caught) + '" r="4.6" fill="#B45309"/>');
      out.push('<line x1="' + X0 + '" x2="' + (X0 + 24) + '" y1="12" y2="12" stroke="#4C5FA8" stroke-width="2.6"/><text class="lab" x="' + (X0 + 30) + '" y="16">' + (vi ? "tốc độ, %" : "speed, %") + '</text><line x1="190" x2="214" y1="12" y2="12" stroke="#B45309" stroke-width="2.6" stroke-dasharray="7 4"/><text class="lab" x="220" y="16">' + (vi ? "sản phẩm mang chloride, %" : "product with chloride, %") + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y0 + 40) + '" text-anchor="end">[Cl⁻], mol/L</text>');
      return out.join("");
    },
  };
})());
