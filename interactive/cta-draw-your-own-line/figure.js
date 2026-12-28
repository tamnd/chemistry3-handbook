/* T3, chapter 3: one batch, and what one chooses to count of its waste. See figure.yaml. */
chbFigure("cta-draw-your-own-line", (function () {
  var W = 460, H = 270, X = 20, K = 350 / 41, GONE = "#8F5B00", GREY = "#6B7280", WATER = "#1F6FB8", ROUND = "#6D28D9", LINE = "#D9480F";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex, dim) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '" style="' + (hex ? "fill:" + ink(hex) + ";" : "") + (dim ? "opacity:.45" : "") + '">' + s + "</text>"; }
  function arrow(x1, y, x2) { return '<path class="axis" d="M' + x1 + " " + y + "H" + x2 + '"/><path d="M' + x2 + " " + y + 'l-7 -3.5v7z" style="fill:var(--ink, #1a1a1a)"/>'; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = 1.2 + (v.solvent ? 14 * (100 - v.back) / 100 : 0) + (v.water ? 25 : 0);
      return { e: e, pmi: e + 1, say: v.solvent && v.water ? "both" : v.solvent ? "solvent" : v.water ? "water" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", lost = 14 * (100 - v.back) / 100, x = X, i, w;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<rect x="180" y="58" width="110" height="60" rx="6" class="axis" style="fill:none"/>' + text(235, 92, vi ? "một mẻ" : "one batch", "middle");
      out += '<rect x="170" y="48" width="130" height="80" rx="10" style="fill:none;stroke:' + LINE + ';stroke-width:2;stroke-dasharray:2 4"/>';
      out += text(140, 72, vi ? "chất phản ứng 2.2 kg" : "reagents 2.2 kg", "end") + arrow(145, 68, 180);
      out += text(140, 92, (vi ? "dung môi" : "solvent") + " 14 kg", "end", null, !v.solvent) + arrow(145, 88, 180);
      out += text(140, 112, (vi ? "nước" : "water") + " 25 kg", "end", null, !v.water) + arrow(145, 108, 180);
      out += arrow(290, 88, 330) + text(336, 92, vi ? "sản phẩm 1 kg" : "product 1 kg", "start");
      if (v.back > 0) out += '<path d="M270 58V30H200V50" style="fill:none;stroke:' + ink(ROUND) + ';stroke-width:1.6"/><path d="M200 58l-4 -8h8z" style="fill:' + ink(ROUND) + '"/>';
      out += text(235, 20, (vi ? "quay lại " : "back ") + (14 - lost).toFixed(1) + " kg", "middle", ROUND);
      out += text(X, 162, vi ? "chất thải được tính, kg" : "waste that counts, in kg", "start", GONE);
      var parts = [[1.2, GONE, 1], [lost, GREY, v.solvent], [25, WATER, v.water]];
      for (i = 0; i < 3; i++) if (parts[i][2] && parts[i][0] > 0) {
        w = parts[i][0] * K;
        out += '<rect x="' + t.f2(x) + '" y="172" width="' + t.f2(w) + '" height="34" style="fill:' + parts[i][1] + ';fill-opacity:.35;stroke:' + ink(parts[i][1]) + '"/>';
        x += w;
      }
      out += text(Math.round(x + 8), 194, "E = " + m.e.toFixed(1), "start");
      out += text(X, 230, (vi ? "chất phản ứng 1.2" : "reagents 1.2"), "start", GONE) + text(X + 130, 230, (vi ? "dung môi " : "solvent ") + lost.toFixed(1), "start", GREY, !v.solvent) + text(X + 250, 230, (vi ? "nước 25" : "water 25"), "start", WATER, !v.water);
      return decimals(out + text(X, 256, vi ? "chữ mờ: không được tính" : "pale: not counted", "start"), t);
    }
  };
})());
