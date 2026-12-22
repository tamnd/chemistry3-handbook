/* P2, chapter 10: a glass of water as a point on the map of calcium and carbonate, both in micromoles per litre. The
   difference of the two ions stays when stone forms or dissolves, so the end point follows from one square root. */
chbFigure("ksp-hyperbola", (function () {
  var W = 440, H = 270, X0 = 52, X1 = 420, Y0 = 220, Y1 = 26, KSP = Math.pow(10, 12 - 8.48), MASS = 0.10009;

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var half = (v.ca - v.co) / 2, r = Math.sqrt(half * half + KSP), stone = (v.ca - r - half) * MASS;
      return { omega: v.ca * v.co / KSP, cae: r + half, coe: r - half, stone: stone,
        say: v.ca + v.co === 0 ? "pure" : Math.abs(stone) < 0.25 ? "near" : stone > 0 ? "full" : "thin" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], k, x;
      function X(a) { return X0 + (X1 - X0) * a / 400; }
      function Y(a) { return Y0 - (Y0 - Y1) * a / 160; }
      function line(cls, a, b, c, d) {
        return '<line class="' + cls + '" x1="' + t.f2(a) + '" y1="' + t.f2(b) + '" x2="' + t.f2(c) + '" y2="' + t.f2(d) + '"/>';
      }
      for (k = 0; k <= 100; k++) {
        x = KSP / 160 * Math.pow(410 * 160 / KSP, k / 100);
        pts.push(t.f2(X(x)) + "," + t.f2(Y(KSP / x)));
      }
      out.push('<path fill="#D8CBB2" fill-opacity="0.5" d="M' + pts.join("L") + "L" + t.f2(X(410)) + "," + Y(160) + 'Z"/>');
      for (k = 0; k <= 400; k += 100) {
        out.push(line("grid", X(k), Y0, X(k), Y1), '<text class="num" x="' + X(k) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>");
      }
      for (k = 0; k <= 150; k += 50) {
        out.push(line("grid", X0, Y(k), X1, Y(k)), '<text class="num" x="' + (X0 - 6) + '" y="' + t.f2(Y(k) + 4) + '" text-anchor="end">' + k + "</text>");
      }
      out.push(line("axis", X0, Y0, X1 + 10, Y0), line("axis", X0, Y0, X0, Y1 - 8), line("ref", X(0), Y(0), X(160), Y(160)));
      out.push('<polyline fill="none" stroke="#1a1a1a" stroke-width="2" points="' + pts.join(" ") + '"/>');
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y0 + 36) + '" text-anchor="end">Ca²⁺, µmol/L</text>',
        '<text class="lab" x="4" y="13">CO₃²⁻, µmol/L</text>');
      out.push('<text class="lab" style="fill:#1a1a1a" x="' + X(395) + '" y="' + Y(146) + '" text-anchor="end">' + (vi ? "quá bão hoà" : "too full") + "</text>");
      out.push('<text class="lab" x="' + X(172) + '" y="' + (Y0 - 4) + '">' + (vi ? "chưa bão hoà" : "thin") + "</text>");
      out.push('<line stroke="#B3472F" stroke-width="2.5" x1="' + t.f2(X(v.ca)) + '" y1="' + t.f2(Y(v.co)) + '" x2="' + t.f2(X(m.cae)) + '" y2="' + t.f2(Y(m.coe)) + '"/>');
      out.push('<circle cx="' + t.f2(X(v.ca)) + '" cy="' + t.f2(Y(v.co)) + '" r="5" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.5"/>');
      out.push('<circle cx="' + t.f2(X(m.cae)) + '" cy="' + t.f2(Y(m.coe)) + '" r="5.5" fill="#B3472F" stroke="#1a1a1a" stroke-width="0.8"/>');
      return out.join("");
    },
  };
})());
