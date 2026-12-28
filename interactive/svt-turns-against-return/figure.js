/* T3, chapter 4: how often a kilogram of solvent works, against the share that comes back. See figure.yaml. */
chbFigure("svt-turns-against-return", (function () {
  var W = 460, H = 330, X0 = 48, X1 = 440, Y0 = 210, Y1 = 34, ROUND = "#6D28D9", GONE = "#8F5B00";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  function px(r) { return X0 + (r - 50) / 50 * (X1 - X0); }
  function py(n) { return Y0 - n / 100 * (Y0 - Y1); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.back / 100;
      return { turns: 1 / (1 - r), bought: 100 * (1 - r), left: 100 * Math.pow(r, 10), say: v.back < 80 ? "low" : v.back < 95 ? "middle" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", k;
      for (k = 0; k <= 100; k += 20) out += '<path class="axis" d="M' + X0 + " " + t.f2(py(k)) + "H" + X1 + '" style="stroke-opacity:.25;fill:none"/>' + text(X0 - 7, Math.round(py(k) + 4), k, "end");
      for (k = 50; k <= 100; k += 10) out += '<path class="axis" d="M' + t.f2(px(k)) + " " + Y0 + 'v5" style="fill:none"/>' + text(Math.round(px(k)), Y0 + 19, k, "middle");
      for (k = 500; k <= 990; k += 2) d += (k === 500 ? "M" : "L") + t.f2(px(k / 10)) + " " + t.f2(py(1 / (1 - k / 1000)));
      out += '<path d="' + d + '" style="fill:none;stroke:' + ink(ROUND) + ';stroke-width:2"/>';
      out += text(X0 - 30, 18, vi ? "số vòng của một kilôgam" : "turns of one kilogram", "start") + text(X1, Y0 + 36, vi ? "phần quay lại, %" : "share that comes back, %", "end");
      var x = px(v.back), y = py(m.turns);
      out += '<path d="M' + t.f2(x) + " " + Y0 + "V" + t.f2(y) + '" style="fill:none;stroke:' + ink(ROUND) + ';stroke-width:1;stroke-dasharray:3 3"/><circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6" style="fill:' + ROUND + '"/>';
      out += text(Math.max(x - 12, X0 + 8), Math.round(v.back < 60 ? y - 14 : y - 5), m.turns.toFixed(1), v.back < 60 ? "start" : "end", ROUND);
      out += text(X0, 272, vi ? "mua thêm cho mỗi mẻ 100 kg" : "bought for each batch of 100 kg", "start", GONE);
      out += '<rect x="' + X0 + '" y="280" width="' + t.f2(6.4 * m.bought) + '" height="22" style="fill:' + GONE + ";fill-opacity:.3;stroke:" + ink(GONE) + '"/>';
      return decimals(out + text(Math.round(X0 + 6.4 * m.bought + 8), 296, m.bought.toFixed(0) + " kg", "start", GONE), t);
    }
  };
})());
