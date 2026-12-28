/* F6, chapter 14: 43 names are drawn by lot from a field with a share of women that the reader sets. Each bar is the chance of one
   number of women. The bars for none, one and two are violet. The still picture is f6-14-how-surprising. */
chbFigure("how-surprising", (function () {
  var VIOLET = "#7C3AED", GREY = "#6B7280", N = 43, X0 = 52, STEP = 19, Y0 = 200, H = 380;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + '"'; }
  function lot(p, k) { var c = 1, j; for (j = 0; j < k; j++) c = c * (N - j) / (j + 1); return c * Math.pow(p, k) * Math.pow(1 - p, N - k); }
  return {
    view: "0 0 540 256",
    model: function (v) {
      var p = v.share / 100, few = 100 * (lot(p, 0) + lot(p, 1) + lot(p, 2));
      return { mean: N * p, few: few, say: v.share === 6.5 ? "chem" : v.share === 13.5 ? "all" : few >= 50 ? "likely" : few >= 10 ? "often" : few >= 1 ? "seldom" : "hardly" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="256"/>'], p = v.share / 100, k, h;
      function text(x, y, words, side, bold) { out.push('<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"); }
      [0, 10, 20, 30, 40].forEach(function (q) { h = H * q / 100; out.push('<line x1="' + (X0 - 4) + '" y1="' + (Y0 - h) + '" x2="' + (X0 + 25 * STEP) + '" y2="' + (Y0 - h) + '" stroke-width="' + (q ? 0.6 : 1.5) + '" ' + ink("stroke", GREY) + "/>"); text(X0 - 8, Y0 - h + 4, q + (vi ? " %" : "%"), "end"); });
      for (k = 0; k < 25; k++) {
        h = Math.max(0.6, H * lot(p, k));
        out.push('<rect x="' + (X0 + STEP * k + 2) + '" y="' + t.f2(Y0 - h) + '" width="' + (STEP - 4) + '" height="' + t.f2(h) + '" ' + ink("fill", k < 3 ? VIOLET : GREY) + "/>");
        if (k < 3 || k % 5 === 0) text(X0 + STEP * (k + 0.5), Y0 + 16, String(k), "middle", k < 3);
      }
      text(X0 + 12.5 * STEP, 238, vi ? "số phụ nữ trong 43 người bốc thăm mà có" : "number of women among 43 names drawn by lot", "middle");
      text(520, 24, (vi ? "hai phụ nữ hoặc ít hơn: " : "two women or fewer: ") + t.num(m.few, m.few < 10 ? 1 : 0) + (vi ? " %" : "%"), "end", true);
      text(520, 42, (vi ? "tỉ lệ phụ nữ trong ngành: " : "share of women in the field: ") + t.num(v.share, 1) + (vi ? " %" : "%"), "end");
      return out.join("");
    }
  };
})());
