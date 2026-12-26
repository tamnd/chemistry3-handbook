/* I2, chapter 5: the gaps of one metal after the other, the metals before stay as grey marks. See figure.yaml. */
chbFigure("row-of-ligands", (function () {
  var W = 480, H = 250, X0 = 40, K = 0.0114;                           // pixels for one per centimetre
  var ROWS = [
    ["Cr(III)", "chromium", [["Cl⁻", 13000], ["F⁻", 16050], ["H₂O", 17400], ["NH₃", 21500], ["en", 21600], ["CN⁻", 26600]]],
    ["Co(III)", "cobalt", [["F⁻", 13000], ["NH₃", 22900], ["CN⁻", 34800]]],
    ["Ni(II)", "nickel", [["H₂O", 8500], ["NH₃", 10750], ["en", 11200]]],
    ["Co(II), 4", "four", [["I⁻", 2700], ["Br⁻", 2900], ["Cl⁻", 3300]]]];
  var HUE = { "Cl⁻": "#15803D", "F⁻": "#4D7C0F", "H₂O": "#C2410C", "NH₃": "#2563EB", "en": "#0E7490", "CN⁻": "#475569", "I⁻": "#6B21A8", "Br⁻": "#9A3412" };
  function px(v) { return X0 + K * v; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = ROWS[v.metal - 1], all = r[2].map(function (p) { return p[1]; }), a = Math.min.apply(null, all), b = Math.max.apply(null, all);
      return { small: a, large: b, ratio: Math.round(100 * b / a) / 100, say: r[1] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n;
      for (n = 0; n <= 36000; n += 6000) {
        out.push('<line x1="' + px(n) + '" y1="24" x2="' + px(n) + '" y2="206" stroke="#94A3B8" stroke-width="0.6"/>',
          '<text class="lab" x="' + px(n) + '" y="224" text-anchor="middle">' + (n < 10000 ? n : n / 1000 + (t.lang === "vi" ? " 000" : ",000")) + "</text>");
      }
      out.push('<line x1="' + px(0) + '" y1="206" x2="' + px(36000) + '" y2="206" stroke="#64748B" stroke-width="1.4"/>');
      ROWS.forEach(function (r, i) {
        var y = 176 - 40 * i, on = i === v.metal - 1;
        if (i > v.metal - 1) return;
        if (!on) out.push('<text class="lab" x="' + (px(0) + 6) + '" y="' + (y + 5) + '" text-anchor="start" style="opacity:0.7">' + r[0] + "</text>");
        r[2].forEach(function (p, j) {
          out.push('<circle cx="' + px(p[1]).toFixed(1) + '" cy="' + y + '" r="' + (on ? 7 : 4) + '" fill="' + (on ? HUE[p[0]] : "#94A3B8") + '"/>');
          if (on) out.push('<text class="lab" x="' + (px(p[1]) + (i === 3 ? 22 * (j - 1) : 0)).toFixed(1) + '" y="' + (y + (j % 2 && i < 3 ? 26 : -13)) + '" text-anchor="middle">' + p[0] + "</text>");
        });
        if (on) out.push('<text class="lab" x="' + px(36000) + '" y="18" text-anchor="end" style="font-weight:700">' + r[0] + "</text>");
      });
      return out.join("");
    },
  };
})());
