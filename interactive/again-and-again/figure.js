/* P10, chapter 8: what several steps leave of the companion and of the wanted nuclide. The still picture is figs/P10/p10-08-steps.py, p10-08-again-and-again. */
chbFigure("again-and-again", (function () {
  var W = 420, H = 262, X0 = 62, X1 = 400, Y0 = 206, Y1 = 34, HOT = "#C2410C", GREEN = "#15803D";
  var WORDS = { en: ["share that is left", "steps", "companion", "wanted nuclide"], vi: ["phần còn lại", "số bước", "chất đi kèm", "nuclide cần lấy"] };

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var left = v.n * Math.log(v.x / 100) / Math.LN10;
      return { left: left, goods: 100 * Math.pow(0.9, v.n), say: left > -2 ? "dirty" : left > -4 ? "cleaner" : "clean" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a = "", b = "", each = Math.log(v.x / 100) / Math.LN10, minus = "\u2212";
      function X(n) { return X0 + 14 + (X1 - X0 - 28) * n / 6; }
      function height(p) { return Y1 - (Y0 - Y1) * p / 12; }
      for (k = 0; k >= -12; k -= 2) {
        out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(height(k)) + '" y2="' + t.f2(height(k)) + '"/>');
        out.push('<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(height(k) + 4) + '" text-anchor="end">' + (k ? '10<tspan dy="-4" font-size="9">' + minus + -k + "</tspan>" : "1") + "</text>");
      }
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/><line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>');
      for (k = 0; k <= 6; k++) {
        out.push('<text class="num" x="' + t.f2(X(k)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + k + "</text>");
        if (k > v.n) continue;
        a += (k ? "L" : "M") + t.f2(X(k)) + " " + t.f2(height(k * each));
        b += (k ? "L" : "M") + t.f2(X(k)) + " " + t.f2(height(k * Math.log(0.9) / Math.LN10));
        out.push('<circle cx="' + t.f2(X(k)) + '" cy="' + t.f2(height(k * Math.log(0.9) / Math.LN10)) + '" r="4.4" fill="' + GREEN + '"/><circle cx="' + t.f2(X(k)) + '" cy="' + t.f2(height(k * each)) + '" r="4.4" fill="' + HOT + '"/>');
      }
      out.push('<path d="' + a + '" fill="none" stroke="' + HOT + '" stroke-width="2"/><path d="' + b + '" fill="none" stroke="' + GREEN + '" stroke-width="2"/>');
      out.push('<text class="lab" x="10" y="16">' + words[0] + '</text><text class="lab" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 38) + '" text-anchor="middle">' + words[1] + "</text>");
      out.push('<circle cx="176" cy="11" r="4.4" fill="' + HOT + '"/><text class="lab" x="185" y="16">' + words[2] + '</text><circle cx="288" cy="11" r="4.4" fill="' + GREEN + '"/><text class="lab" x="297" y="16">' + words[3] + "</text>");
      return out.join("");
    },
  };
})());
