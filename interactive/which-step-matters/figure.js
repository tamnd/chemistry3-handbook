/* F5, chapter 8: what 10 percent more of one constant does to three traces of clean air at noon. The numbers come from 24 runs of the day,
   in Python (figs/F5/f5-08-air.py) and in Go (examples/F5/cmd/08-weigh). The still twin is figs/F5/f5-08-air.py. */
chbFigure("which-step-matters", (function () {
  var W = 460, H = 290, X0 = 44, X1 = 446, Y0 = 48, Y1 = 236;
  var CHANGE = [
    [-0.2340, 5.7237, -0.4287], [0.4647, 2.2749, 3.7605], [0.0011, 0.2799, -0.0017], [0.0096, 0.2983, -2.0979],
    [-0.0021, 0.0657, -2.8487], [0.1375, -3.5764, 0.1377], [0.0598, -1.5318, 0.0719], [-0.2154, 5.2815, -0.3870],
    [0, 0, 0], [0, 0, 0], [0.0399, -3.5304, -1.9226], [0.1697, -3.6649, 8.2812],
    [0.0019, -0.3728, -3.8228], [0, 0, 0], [0, 0, 0], [0, 0, 0],
    [0, 0, 0], [0.0890, 0.3558, 2.9120], [0.3247, 1.1552, 0.1166], [-0.3168, -1.4123, -2.4962],
    [-0.1796, 0.7930, 0.4923], [-0.0316, -0.7877, 1.0994], [-0.0869, -0.3711, -2.8345], [-0.2098, -2.0089, -2.4400]];
  var STEPS = [
    "O₃ → O* + O₂", "NO₂ → NO + O", "H₂O₂ → HO + HO", "HCHO → H + HCO",
    "HCHO → H₂ + CO", "O* + N₂ → O + N₂", "O* + O₂ → O + O₂", "O* + H₂O → HO + HO",
    "O + O₂ + N₂ → O₃ + N₂", "O + O₂ + O₂ → O₃ + O₂", "HO + CO → H + CO₂", "HO + CH₄ → CH₃ + H₂O",
    "HO + HCHO → HCO + H₂O", "H + O₂ + N₂ → HO₂ + N₂", "HCO + O₂ → CO + HO₂", "CH₃ + O₂ → CH₃O₂",
    "CH₃O + O₂ → HCHO + HO₂", "CH₃O₂ + NO → CH₃O + NO₂", "HO₂ + NO → HO + NO₂", "NO + O₃ → NO₂ + O₂",
    "HO₂ + O₃ → HO + O₂ + O₂", "HO₂ + HO₂ → H₂O₂ + O₂", "HO₂ + CH₃O₂ → CH₃OOH + O₂", "HO + NO₂ → HNO₃"];
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = CHANGE[v.j - 1], ho = Math.abs(c[1]), top = Math.max(Math.abs(c[0]), ho, Math.abs(c[2]));
      return { o3: c[0], ho: c[1], hcho: c[2], say: top < 0.05 ? "none" : top < 2 ? "little" : ho >= 2 ? "much" : "elsewhere" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, x, y, on, w = (X1 - X0) / 24;
      function py(s) { return Y1 - (Y1 - Y0) * (s + 5) / 11.6; }
      function text(a, b, s, at, bold) { return '<text x="' + a + '" y="' + b + '" font-size="13" text-anchor="' + (at || "start") + '" fill="currentColor"' + (bold ? ' font-weight="700"' : "") + ">" + s + "</text>"; }
      out += '<path d="M' + X0 + " " + (Y0 - 6) + "V" + Y1 + '" fill="none" stroke="currentColor" stroke-width="1.2"/>';
      for (i = -4; i <= 6; i += 2) out += '<path d="M' + X0 + " " + py(i).toFixed(1) + 'h-5" stroke="currentColor"/>' + text(X0 - 9, (py(i) + 4).toFixed(1), (i < 0 ? "\u2212" : "") + Math.abs(i), "end");
      out += '<path d="M' + X0 + " " + py(0).toFixed(1) + "H" + X1 + '" stroke="currentColor" stroke-width="1"/>';
      for (i = 0; i < 24; i++) {
        on = i === v.j - 1; x = X0 + w * (i + 0.16); y = py(Math.max(0, CHANGE[i][1]));
        out += '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + (w * 0.68).toFixed(1) + '" height="' + Math.max(1, Math.abs(py(CHANGE[i][1]) - py(0))).toFixed(1) + '" style="fill:color-mix(in srgb, ' + (on ? "#B45309" : "#1D4ED8") + ' 78%, var(--ink, #1a1a1a))"/>';
        if (on || (i % 4 === 0 && Math.abs(i - v.j + 1) > 1)) out += text((X0 + w * (i + 0.5)).toFixed(1), Y1 + 20, i + 1, "middle", on);
      }
      out += text(X0 + 8, 16, vi ? "HO lúc giữa trưa thay đổi, %" : "change of HO at noon, in percent") + text(X1, 38, v.j + ":  " + STEPS[v.j - 1], "end", true);
      return out + text((X0 + X1) / 2, 278, vi ? "số thứ tự của giai đoạn trong danh sách" : "number of the step in the list", "middle");
    },
  };
})());
