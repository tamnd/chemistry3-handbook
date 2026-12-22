/* S13, chapter 8: the line of the slips is folded after n slips; see figure.yaml. The still picture is figs/S13/s13-08-fold-the-line.py. */
chbFigure("fold-the-line", (function () {
  var W = 400, H = 236, INK = ["#1D4ED8", "#0D9488", "#4D7C0F", "#A16207", "#C2410C", "#BE123C", "#86198F"];
  var LINE = ["Li", "Be", "B", "C", "N", "O", "F", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "K", "Ca"];
  var OX = [1, 2, 3, 4, 5, 0, 0, 1, 2, 3, 4, 5, 6, 7, 1, 2];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k, pairs = 0, fit = 0;
      for (k = 0; k + v.n < 16; k++) if (OX[k] && OX[k + v.n]) { pairs++; if (OX[k] === OX[k + v.n]) fit++; }
      return { pairs: pairs, fit: fit, say: fit === pairs ? "all" : "none" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y, w = 36, h = 50, x0 = (W - w * v.n) / 2, c;
      for (k = 0; k < 16; k++) {
        x = x0 + w * (k % v.n); y = 14 + (h + 3) * Math.floor(k / v.n); c = OX[k] ? INK[OX[k] - 1] : "#6B7280";
        out.push('<rect x="' + t.f2(x + 1.5) + '" y="' + t.f2(y) + '" width="' + (w - 3) + '" height="' + h + '" rx="3" stroke-width="1.3" fill-opacity="' + (OX[k] ? 0.18 : 0) + '" fill="' + c + '" ' + ink("stroke", c) + "/>");
        out.push('<text class="lab" x="' + t.f2(x + w / 2) + '" y="' + t.f2(y + 21) + '" text-anchor="middle">' + LINE[k] + "</text>");
        out.push('<text class="num" x="' + t.f2(x + w / 2) + '" y="' + t.f2(y + 41) + '" text-anchor="middle">' + (OX[k] || "–") + "</text>");
      }
      return out.join("");
    },
  };
})());
