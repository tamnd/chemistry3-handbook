/* T3, chapter 11: two hills of results, and how often the one with the larger middle is the larger one. See figure.yaml. */
chbFigure("fpr-how-often-wins-b", (function () {
  var W = 460, H = 280, L = 20, R = 440, TOP = 62, FOOT = 226, MOST = 6, MASS = "#465B73", PAPER = "#8F5B00";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  /* the area of the normal hill to the left of z, for z not below 0, with the rule of Simpson */
  function area(z) {
    if (z > 8) { return 1; }
    var n = 400, h = z / n, s = 1 + Math.exp(-z * z / 2), i;
    for (i = 1; i < n; i++) { s += (i % 2 ? 4 : 2) * Math.exp(-(i * h) * (i * h) / 2); }
    return 0.5 + s * h / 3 / Math.sqrt(2 * Math.PI);
  }
  function hill(x, mid, s) { var u = Math.log(x / mid) / s; return Math.exp(-u * u / 2) / x; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = 100 * area(Math.log(v.ratio) / (v.spread * Math.sqrt(2 * (1 - v.common / 100))));
      return { larger: p, loser: 100 - p, say: p < 75 ? "same" : p <= 95 ? "probably" : "sure" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i;
      var peak = Math.max(hill(Math.exp(-v.spread * v.spread), 1, v.spread), 1e-9);
      function px(x) { return t.f2(L + (R - L) * x / MOST); }
      function curve(mid, hex, dash) {
        var d = "", k, x, y;
        for (k = 1; k <= 240; k++) { x = MOST * k / 240; y = hill(x, mid, v.spread) / peak; d += (k > 1 ? "L" : "M") + px(x) + " " + t.f2(FOOT - (FOOT - TOP) * y); }
        return '<path d="' + d + '" style="fill:' + hex + ';fill-opacity:.12;stroke:' + ink(hex) + ';stroke-width:2.2' + (dash ? ";stroke-dasharray:6 4" : "") + '"/>';
      }
      out += curve(1, MASS, false) + curve(v.ratio, PAPER, true);
      for (i = 0; i <= MOST; i++) { out += '<text class="num" x="' + px(i) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + i + "</text>"; }
      out += '<line class="axis" x1="' + L + '" y1="' + FOOT + '" x2="' + R + '" y2="' + FOOT + '"/>';
      out += text(8, 18, vi ? "nét liền: A, trung vị 1" : "full line: A, middle 1", "start", MASS) + text(W - 8, 18, (vi ? "nét đứt: B, trung vị " : "broken line: B, middle ") + v.ratio.toFixed(2), "end", PAPER);
      out += text(W - 8, 42, (vi ? "B lớn hơn trong " : "B is larger in ") + Math.round(m.larger) + (vi ? " trên 100 cặp" : " of 100 pairs"), "end");
      return decimals(out + text(Math.round((L + R) / 2), FOOT + 40, vi ? "kết quả, chia cho trung vị của A" : "result, divided by the middle of A", "middle"), t);
    }
  };
})());
