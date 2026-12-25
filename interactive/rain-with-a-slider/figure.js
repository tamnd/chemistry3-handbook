/* E2, chapter 7: the pH of water with nothing in it but carbon dioxide, against the gas in the air; see figure.yaml. */
chbFigure("rain-with-a-slider", (function () {
  var W = 440, H = 270, X0 = 36, X1 = 292, Y0 = 218, Y1 = 26, LOW = 3.5, HIGH = 7.5, KA = 4.45e-7, KH = 0.0345;
  var LINE = "#0F6868", RED = "#BE123C", BLUE = "#0369A1", G0 = 326, G1 = 424, TOP = 62, FLOOR = 214;
  var MARKS = [[278, "1750", -1], [425.6, "2025", 1], [20000, "soil", 1]];

  function acid(ppm) { return Math.sqrt(KA * KH * ppm * 1e-6); }        // mol/L
  function pH(ppm) { return -Math.log(acid(ppm)) / Math.LN10; }
  function log(x) { return Math.log(x) / Math.LN10; }
  function X(e) { return X0 + (X1 - X0) * (e - 1) / 5; }
  function Y(p) { return Y0 - (Y0 - Y1) * (p - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(c, x, y, u, w, more) { return '<line class="' + c + '" x1="' + x.toFixed(2) + '" y1="' + y.toFixed(2) + '" x2="' + u.toFixed(2) + '" y2="' + w.toFixed(2) + '"' + (more || "") + "/>"; }
  function text(c, x, y, s, side, hex) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ppm = Math.pow(10, v.e), h = acid(ppm);
      return { ppm: ppm, ph: pH(ppm), h: 1e6 * h, share: 100 * KA / (KA + h),
        say: v.e < 2.25 ? "thin" : v.e <= 2.8 ? "air" : v.e < 4 ? "between" : v.e <= 4.7 ? "soil" : v.e < 5.7 ? "between" : "soda" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, n, a, b;
      for (k = 4; k <= 7; k++) out.push(line("grid", X0, Y(k), X1, Y(k)), text("num", X0 - 6, Y(k) + 3.5, k, "end"));
      for (k = 1; k <= 6; k++) out.push(line("grid", X(k), Y0, X(k), Y1), text("num", X(k), Y0 + 14, "10" + ["", "¹", "²", "³", "⁴", "⁵", "⁶"][k]));
      out.push(line("axis", X0, Y0, X1, Y0), line("axis", X0, Y0, X0, Y1 - 4), text("lab", X0, 14, "pH", "start"), text("lab", (X0 + X1) / 2, Y0 + 32, vi ? "CO₂ trong không khí, ppm" : "CO₂ in the air, ppm"));
      out.push(line("ref", X0, Y(7), X1, Y(7)), text("num", X1 - 4, Y(7) - 6, vi ? "nước tinh khiết, không có khí" : "pure water without any air", "end"));
      out.push('<line stroke-width="2.4" style="' + ink("stroke", LINE) + '" x1="' + X(1) + '" y1="' + Y(pH(10)).toFixed(2) + '" x2="' + X(6) + '" y2="' + Y(pH(1e6)).toFixed(2) + '"/>');
      MARKS.forEach(function (r) {
        a = X(log(r[0])); b = Y(pH(r[0]));
        out.push('<circle cx="' + a.toFixed(2) + '" cy="' + b.toFixed(2) + '" r="3.2" style="' + ink("fill", LINE) + '"/>');
        out.push(text("num", a + 5 * r[2], b + (r[2] < 0 ? 16 : -8), r[1] === "soil" && vi ? "đất" : r[1], r[2] < 0 ? "end" : "start"));
      });
      a = X(v.e); b = Y(m.ph);
      out.push(line("ref", a, Y0, a, b), line("ref", X0, b, a, b), '<circle cx="' + a.toFixed(2) + '" cy="' + b.toFixed(2) + '" r="6" style="' + ink("fill", RED) + '"/>');
      // the glass: one dot for each half micromole of hydrogen ions in a litre
      out.push('<rect x="' + G0 + '" y="' + TOP + '" width="' + (G1 - G0) + '" height="' + (FLOOR - TOP) + '" fill="' + BLUE + '" fill-opacity="0.14"/>');
      out.push('<path class="axis" fill="none" d="M' + G0 + "," + (TOP - 14) + " V" + FLOOR + " H" + G1 + " V" + (TOP - 14) + '"/>');
      n = Math.round(2 * m.h);
      for (k = 0; k < n; k++) {
        a = (0.5 + k * 0.7548776662) % 1; b = (0.5 + k * 0.5698402910) % 1;
        out.push('<circle cx="' + (G0 + 6 + a * (G1 - G0 - 12)).toFixed(1) + '" cy="' + (TOP + 6 + b * (FLOOR - TOP - 12)).toFixed(1) + '" r="2.6" style="' + ink("fill", RED) + '"/>');
      }
      out.push(text("lab", (G0 + G1) / 2, 30, "pH " + t.num(m.ph, 2)), text("num", (G0 + G1) / 2, FLOOR + 16, vi ? "một chấm: 0,5 µmol" : "one dot: 0.5 µmol"),
        text("num", (G0 + G1) / 2, FLOOR + 31, vi ? "H⁺ trong một lít" : "of H⁺ in a litre"));
      return out.join("");
    },
  };
})());
