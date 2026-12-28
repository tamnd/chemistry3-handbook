/* P10, chapter 11: the yields of the mass numbers 70 to 165, uranium-235 with slow neutrons, from data/P10/split-yields/extract/mass-numbers.csv. */
chbFigure("two-hump-yields", (function () {
  var W = 440, H = 280, L = 40, R = 428, TOP = 30, FOOT = 232, LO = 70, HI = 165, HIGH = 8.6, BLUE = "#1D4ED8", RUST = "#C2410C", GREY = "#94A3B8";
  var Y = [0, 1e-05, 3e-05, 0.0001, 0.00034, 0.00083, 0.00478, 0.00849, 0.02045, 0.04871, 0.12757, 0.19811, 0.32846, 0.55582, 0.99822, 1.32675,
    1.96282, 2.53443, 3.49723, 4.76675, 5.81825, 5.87267, 5.99637, 6.3339, 6.4981, 6.54515, 6.30604, 5.9385, 5.7728, 6.16093, 6.24939, 5.16686,
    4.28684, 3.10311, 1.87435, 0.94693, 0.41077, 0.13962, 0.05727, 0.02886, 0.02514, 0.01969, 0.01183, 0.01597, 0.01288, 0.01136, 0.01604, 0.01231,
    0.01359, 0.01381, 0.01456, 0.0126, 0.01803, 0.01506, 0.03163, 0.02604, 0.05941, 0.12024, 0.33062, 0.70608, 1.77877, 2.87867, 4.29629, 6.59387,
    7.75947, 6.64655, 6.32835, 6.23779, 6.7492, 6.39275, 6.32087, 5.85816, 5.8344, 5.9715, 5.47194, 3.9555, 2.98775, 2.2321, 1.66334, 1.05373,
    0.65111, 0.4204, 0.2526, 0.14773, 0.06973, 0.03085, 0.01334, 0.00657, 0.00194, 0.00106, 0.00031, 8e-05, 3e-05, 1e-05, 0, 0];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function px(a) { return L + (R - L) * (a - LO + 0.5) / (HI - LO + 1); }
  function py(y) { return FOOT - (FOOT - TOP) * y / HIGH; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.mass;
      return { here: Y[a - LO], two: 234 - a, three: 233 - a,
        say: a === 117 ? "half" : a >= 85 && a <= 104 ? "light" : a >= 130 && a <= 149 ? "heavy" : a > 104 && a < 130 ? "between" : "outside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a, y, x;
      for (k = 0; k <= 8; k += 2) {
        y = t.f2(py(k));
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/><text class="num" x="' + (L - 6) + '" y="' + t.f2(py(k) + 4) + '" text-anchor="end">' + k + "</text>");
      }
      for (a = LO; a <= HI; a++) {
        x = a === v.mass ? BLUE : a === m.two || a === m.three ? RUST : GREY;
        out.push('<rect x="' + t.f2(px(a) - 1.6) + '" y="' + t.f2(py(Y[a - LO])) + '" width="3.2" height="' + t.f2(FOOT - py(Y[a - LO])) + '" style="' + ink("fill", x) + '"/>');
        if (a % 10 === 0) { out.push('<text class="num" x="' + t.f2(px(a)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + a + "</text>"); }
      }
      out.push('<circle r="4.5" cx="' + t.f2(px(v.mass)) + '" cy="' + t.f2(py(m.here)) + '" style="' + ink("fill", BLUE) + '"/>');
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="8" y="17" text-anchor="start">' + (vi ? "nguyên tử cho 100 lần phân hạch" : "atoms for 100 splits") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 37) + '" text-anchor="middle">' + (vi ? "số khối" : "mass number") + "</text>");
      out.push('<text class="lab" x="' + t.f2(px(117)) + '" y="52" text-anchor="middle" style="' + ink("fill", BLUE) + '">' + (vi ? "xanh: mảnh này" : "blue: the piece") + "</text>");
      out.push('<text class="lab" x="' + t.f2(px(117)) + '" y="70" text-anchor="middle" style="' + ink("fill", RUST) + '">' + (vi ? "nâu đỏ: mảnh kia" : "rust: its partner") + "</text>");
      return out.join("");
    },
  };
})());
