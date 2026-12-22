/* F2, chapter 7: a circle of paper, two folds, one open pocket, and a cone that opens by 60 degrees whatever the size of the paper. */
chbFigure("fold-the-paper", (function () {
  var W = 440, H = 270, S = 1.35, INK = "#1a1a1a", FOLD = "#B3472F", WATER = "#A3BED5", LINE = "#3E78A8", GLASS = "#5F6B78";
  var LIGHT = ["#EEEEEE", "#E0E0E0", "#C9C9C9", "#DCDCDC"], C = Math.sqrt(3) / 2;

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var R = v.width / 2, h = R * C;
      return { angle: 2 * Math.asin(0.5) * 180 / Math.PI, high: h, holds: Math.PI / 3 * (R / 2) * (R / 2) * h / 1000, say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], f = t.f2;
      var r = S * v.width / 2, x = 150, y = 135, k, d, h = r * C, tip;
      function path(p, fill, stroke, w, more) { out.push('<path d="' + p + '" fill="' + fill + '" stroke="' + stroke + '" stroke-width="' + w + '"' + (more || "") + "/>"); }
      function text(a, b, s, anchor, cls) { out.push('<text class="' + (cls || "lab") + '" x="' + f(a) + '" y="' + f(b) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"); }
      if (v.step === 0) {
        out.push('<circle cx="' + x + '" cy="' + y + '" r="' + f(r) + '" fill="' + LIGHT[0] + '" stroke="' + INK + '" stroke-width="1.8"/>');
        path("M" + f(x - r) + " " + y + "H" + f(x + r), "none", FOLD, 1.8, ' stroke-dasharray="7 5"');
      } else if (v.step === 1) {
        y = 190;
        path("M" + f(x - r) + " " + y + "A" + f(r) + " " + f(r) + " 0 0 1 " + f(x + r) + " " + y + "Z", LIGHT[1], INK, 1.8);
        path("M" + x + " " + y + "V" + f(y - r), "none", FOLD, 1.8, ' stroke-dasharray="7 5"');
      } else if (v.step === 2) {
        y = 190;
        path("M" + x + " " + y + "H" + f(x - r) + "A" + f(r) + " " + f(r) + " 0 0 1 " + x + " " + f(y - r) + "Z", LIGHT[2], INK, 1.8);
      } else if (v.step === 3) {
        tip = 205;
        path("M" + x + " " + tip + "L" + f(x - r / 2) + " " + f(tip - h) + "A" + f(r / 2) + " " + f(r / 9) + " 0 0 0 " + f(x + r / 2) + " " + f(tip - h) + "Z", LIGHT[3], INK, 1.8);
        out.push('<ellipse cx="' + x + '" cy="' + f(tip - h) + '" rx="' + f(r / 2) + '" ry="' + f(r / 9) + '" fill="' + LIGHT[0] + '" stroke="' + INK + '" stroke-width="1.8"/>');
        for (k = 1; k < 3; k++) path("M" + f(x - r / 2 + 6 * k) + " " + f(tip - h + 3 + 4 * k) + "L" + f(x + 1.5 * k) + " " + f(tip - 5 * k), "none", INK, 1.2);
        text(x - r / 2 - 14, tip - h + 18, "3");
        text(x + r / 2 + 14, tip - h + 18, "1");
      } else {
        tip = 205;
        d = 100 * S;
        k = h - 10 * S;
        path("M" + x + " " + (tip - 6) + "L" + f(x - k * 0.57735) + " " + f(tip - 6 - k) + "H" + f(x + k * 0.57735) + "Z", WATER, "none", 0);
        path("M" + f(x - k * 0.57735) + " " + f(tip - 6 - k) + "H" + f(x + k * 0.57735), "none", LINE, 1.6);
        for (k = 0; k < 3; k++) path("M" + x + " " + (tip - 6 - 5 * k) + "L" + f(x - r / 2) + " " + f(tip - 6 - 5 * k - h), "none", "#7A7A7A", 2);
        path("M" + x + " " + (tip - 6) + "L" + f(x + r / 2) + " " + f(tip - 6 - h), "none", "#7A7A7A", 2);
        path("M" + f(x - d / 2) + " " + f(tip - d * C) + "L" + (x - 6) + " " + (tip - 4) + "V262M" + f(x + d / 2) + " " + f(tip - d * C) + "L" + (x + 6) + " " + (tip - 4) + "V256M" + (x - 6) + " 262L" + (x + 6) + " 256", "none", GLASS, 2.2);
      }
      /* the numbers of the cone, at the right */
      if (v.step > 2) {
        path("M350 200L" + f(350 - r / 2) + " " + f(200 - h) + "H" + f(350 + r / 2) + "Z", "none", INK, 1.6);
        path("M" + f(350 - 12) + " " + f(200 - 24 * C) + "A24 24 0 0 1 " + f(350 + 12) + " " + f(200 - 24 * C), "none", FOLD, 1.8);
        text(350, 220, "60°", "middle", "num");
        text(350 + r / 4 + 12, 200 - h / 2 + 12, t.num(v.width / 2, 0) + " mm", "start", "num");
        text(350, 200 - h - 10, t.num(v.width / 2, 0) + " mm", "middle", "num");
      } else {
        text(350, 110, vi ? "số lớp giấy" : "layers of paper");
        text(350, 142, String([1, 2, 4][v.step]), "middle", "num");
      }
      return out.join("");
    },
  };
})());
