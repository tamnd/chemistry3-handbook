/* P2, chapter 2: a row of glasses, each with 1/F of the one before, and under it the number of molecules on a log scale. */
chbFigure("serial-dilution", (function () {
  var W = 400, H = 270, NA = 6.02214076e23;
  var M = 37 * 12.011 + 34 * 1.008 + 2 * 14.007 + 2 * 22.990 + 9 * 15.999 + 3 * 32.06;
  var N1 = 1e-3 / M * NA, A1 = 1.30e5 * (1e-3 / M / 0.200) * 6;
  var LIMIT = -Math.log10(0.98) / A1, X0 = 44, STEP = 14.4, TOP = 92, LOW = 250, PMAX = 19, PMIN = -2;

  function lg(f, g) { return Math.log10(N1) - (g - 1) * Math.log10(f); }
  function colour(share) {
    return "rgb(" + [1.0, 0.10, 0.03].map(function (k) { return Math.round(255 * Math.pow(10, -A1 * share * k)); }).join(",") + ")";
  }
  function yOf(p) { return LOW - (p - PMIN) / (PMAX - PMIN) * (LOW - TOP); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var share = Math.pow(v.f, -(v.g - 1)), p = lg(v.f, v.g);
      return { power: p, red: 100 * Math.pow(10, -A1 * share),
        say: p < 0 ? "chance" : p < 3 ? "few" : share < LIMIT ? "hidden" : "blue" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], g, x, p;
      for (p = 0; p <= 18; p += 6) {
        out.push('<path class="ref" d="M' + X0 + " " + t.f2(yOf(p)) + "H" + (W - 6) + '"/>');
        out.push('<text class="tick" x="' + (X0 - 4) + '" y="' + t.f2(yOf(p) + 4) + '" text-anchor="end">' + (p ? "10<tspan dy=\"-4\" font-size=\"70%\">" + p + "</tspan>" : "1") + "</text>");
      }
      var eye = Math.log10(N1 * LIMIT);
      out.push('<path class="path" stroke-dasharray="5 4" d="M' + X0 + " " + t.f2(yOf(eye)) + "H" + (W - 6) + '"/>');
      out.push('<text class="lab" x="' + (W - 8) + '" y="' + t.f2(yOf(eye) - 5) + '" text-anchor="end">' + (vi ? "dưới vạch này mắt không thấy màu" : "the eye sees no blue below this line") + "</text>");
      for (g = 1; g <= v.g; g++) {
        x = X0 + 6 + (g - 1) * STEP;
        out.push('<rect x="' + t.f2(x) + '" y="24" width="10.4" height="26" fill="' + colour(Math.pow(v.f, -(g - 1))) + '"/>');
        out.push('<path class="glass" d="M' + t.f2(x) + " 14V50H" + t.f2(x + 10.4) + 'V14"/>');
        p = lg(v.f, g);
        if (p >= PMIN) out.push('<circle cx="' + t.f2(x + 5.2) + '" cy="' + t.f2(yOf(p)) + '" r="3.6" fill="' + (p >= 0 ? "#1557B0" : "#ffffff") + '" stroke="#1a1a1a" stroke-width="0.8"/>');
        if (g === 1 || g % 4 === 0 || g === v.g && g % 4 !== 1) out.push('<text class="tick" x="' + t.f2(x + 5.2) + '" y="64" text-anchor="middle">' + g + "</text>");
      }
      out.push('<text class="lab" x="' + X0 + '" y="' + (TOP - 8) + '">' + (vi ? "số phân tử trong mỗi ly" : "molecules in each glass") + "</text>");
      if (lg(v.f, v.g) < PMIN) out.push('<text class="lab" x="' + (W - 8) + '" y="' + (LOW + 14) + '" text-anchor="end">' + (vi ? "các ly sau nằm ngoài hình" : "the later glasses lie below the picture") + "</text>");
      return out.join("");
    },
  };
})());
