/* B2, chapter 1: one mole of oxygen for a mixture of sugar and fat; see figure.yaml. Left: the ratio line. Right: heat and masses as bars. */
chbFigure("fuel-mixer", (function () {
  var W = 460, H = 240, BROWN = "#A16207", SLATE = "#334155", X0 = 40, X1 = 222, Y0 = 188, Y1 = 34, LOW = 16 / 23;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>";
  }
  function bar(x, y, w, h, hex) {
    return h < 0.05 ? "" : '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w + '" height="' + h.toFixed(1) + '" fill-opacity="0.45" stroke-width="1.2" ' +
      'fill="' + hex + '" ' + ink("stroke", hex) + "/>";
  }
  function X(r) { return X0 + (r - 0.7) / 0.3 * (X1 - X0); }
  function Y(s) { return Y0 - s * (Y0 - Y1); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.x / 100;
      return { rq: x + (1 - x) * LOW, heat: x * 2805 / 6 + (1 - x) * 9977.6 / 23, sugar: x * 180.16 / 6, fat: (1 - x) * 256.42 / 23,
        say: x < 0.3 ? "fat" : x > 0.7 ? "sugar" : "mix" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, s = v.x / 100, a = s * 2805 / 6, h;
      out += line("axis", X0 - 4, Y0, X1, Y0) + line("axis", X0 - 4, Y0, X0 - 4, Y1);
      for (k = 0; k < 4; k++) out += line("axis", X(0.7 + 0.1 * k), Y0, X(0.7 + 0.1 * k), Y0 + 4) + text(X(0.7 + 0.1 * k), Y0 + 17, (0.7 + 0.1 * k).toFixed(1));
      for (k = 0; k < 3; k++) out += line("axis", X0 - 8, Y(k / 2), X0 - 4, Y(k / 2)) + text(X0 - 11, Y(k / 2) + 3.5, [0, 50, 100][k], "end");
      out += text(10, 18, vi ? "oxygen cho đường, %" : "oxygen to sugar, %", "start") + text((X0 + X1) / 2, 226, "RQ");
      out += line("", X(LOW), Y(0), X(1), Y(1), ' stroke-width="2.4" ' + ink("stroke", BROWN));
      out += line("", X(m.rq), Y(s), X(m.rq), Y0, ' stroke-width="1.2" stroke-dasharray="4 4" ' + ink("stroke", SLATE));
      out += '<circle cx="' + X(m.rq).toFixed(1) + '" cy="' + Y(s).toFixed(1) + '" r="5.5" ' + ink("fill", BROWN) + "/>";
      /* heat, 500 kJ = 148; masses, 32 g = 148 */
      h = 148 / 500;
      out += line("axis", 250, Y0, 450, Y0);
      out += bar(262, Y0 - a * h, 44, a * h, BROWN) + bar(262, Y0 - m.heat * h, 44, (m.heat - a) * h, SLATE);
      out += text(284, 26, vi ? "nhiệt" : "heat") + text(284, 41, m.heat.toFixed(0) + " kJ");
      h = 148 / 32;
      out += bar(336, Y0 - m.sugar * h, 40, m.sugar * h, BROWN) + bar(398, Y0 - m.fat * h, 40, m.fat * h, SLATE);
      out += text(356, Y0 - m.sugar * h - 6, m.sugar.toFixed(1) + " g") + text(418, Y0 - m.fat * h - 6, m.fat.toFixed(1) + " g");
      return decimals(out + text(284, 205, vi ? "cả hai" : "both") + text(356, 205, vi ? "đường" : "sugar") + text(418, 205, vi ? "chất béo" : "fat"), t);
    },
  };
})());
