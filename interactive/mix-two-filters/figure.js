/* E1, chapter 4: two filters in one liquid; see figure.yaml. The still picture is figs/E1/e1-04-mix-two-filters.py. */
chbFigure("mix-two-filters", (function () {
  var W = 400, H = 236, X0 = 40, X1 = 384, Y0 = 194, TOP = 160, MAX = 2, GREEN = "#0F766E", VIOLET = "#6D28D9", INK = "#1F2937";
  var OCR = [0.787, 0.852, 0.912, 0.966, 1, 1, 0.963, 0.889, 0.807, 0.71, 0.56, 0.455, 0.358, 0.233, 0.162, 0.119, 0.085, 0.065, 0.045, 0.028, 0.023, 0.02, 0.028, 0.014, 0.011];
  var AVO = [0.304, 0.296, 0.279, 0.261, 0.239, 0.243, 0.282, 0.354, 0.436, 0.514, 0.6, 0.725, 0.846, 0.918, 0.971, 1, 0.986, 0.907, 0.768, 0.646, 0.507, 0.3, 0.114, 0.036, 0];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function px(w) { return X0 + ((X1 - X0) * (w - 280)) / 120; }
  function py(a) { return Y0 - (TOP * Math.min(a, MAX)) / MAX; }
  function both(v, i) { return 0.034 * v.o * OCR[i] + 0.11 * v.a * AVO[i]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i, low = 99, at = 0;
      for (i = 2; i <= 18; i++) if (both(v, i) < low) { low = both(v, i); at = 280 + 5 * i; }
      return { b: both(v, 6), u: both(v, 16), low: low, thru: 100 * Math.pow(10, -low), at: at, say: v.o + v.a === 0 ? "none" : low >= 0.30103 ? "closed" : "gap" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, w;
      function line(f, hex, width, dash) {
        var d = "", i;
        for (i = 0; i < 25; i++) d += (i ? "L" : "M") + t.f2(px(280 + 5 * i)) + " " + t.f2(py(f(i)));
        return '<path d="' + d + '" fill="none" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="5 4"' : "") + " " + ink("stroke", hex) + "/>";
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + t.f2(px(290)) + '" y="' + (Y0 - TOP) + '" width="' + t.f2(px(370) - px(290)) + '" height="' + TOP + '" fill="#F5C518" opacity="0.13"/>');
      for (k = 0; k <= 4; k++) out.push('<text class="num" x="' + (X0 - 6) + '" y="' + t.f2(py(k / 2) + 4) + '" text-anchor="end">' + t.num(k / 2, 1) + "</text>");
      for (w = 280; w <= 400; w += 20) out.push('<text class="num" x="' + t.f2(px(w)) + '" y="' + (Y0 + 14) + '" text-anchor="middle">' + w + "</text>");
      out.push('<text class="num" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 30) + '" text-anchor="middle">' + (vi ? "bước sóng, nm" : "wavelength in nm") + '</text><text class="num" x="4" y="14">' +
        (vi ? "độ hấp thụ" : "absorbance") + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y0 - TOP) + '"/>');
      out.push(line(function (i) { return 0.034 * v.o * OCR[i]; }, GREEN, 1.8, true) + line(function (i) { return 0.11 * v.a * AVO[i]; }, VIOLET, 1.8, true));
      out.push(line(function (i) { return both(v, i); }, INK, 2.8, false));
      out.push('<circle cx="' + t.f2(px(m.at)) + '" cy="' + t.f2(py(m.low)) + '" r="5" ' + ink("fill", "#BE123C") + "/>");
      out.push('<text class="lab" x="' + t.f2(px(302)) + '" y="28" text-anchor="middle" ' + ink("fill", GREEN) + '>octocrylene</text><text class="lab" x="' + t.f2(px(357)) + '" y="28" text-anchor="middle" ' +
        ink("fill", VIOLET) + ">avobenzone</text>");
      return out.join("");
    },
  };
})());
