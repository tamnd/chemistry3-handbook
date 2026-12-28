/* T3, chapter 5: the catalyst against the mistakes, and what it saves to halve one of them. See figure.yaml. */
chbFigure("cbr-which-saves-more", (function () {
  var W = 460, H = 390, X0 = 48, X1 = 440, Y0 = 220, Y1 = 40, ROUND = "#6D28D9", GONE = "#8F5B00", WATER = "#1F6FB8", PAST = 100, LOST = 5;
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  function px(s) { return X0 + (s - 80) / 20 * (X1 - X0); }
  function py(l) { return Y0 - l / 1.5 * (Y0 - Y1); }
  function wrong(s) { return (1 / s - 1) * (1 + LOST); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.choice / 100, c = v.load / 100 * PAST, w = wrong(s), a = c / 2, b = w - wrong((1 + s) / 2), q = b / a;
      return { catalyst: c, mistakes: w, halfload: a, halfwrong: b, say: q > 1.25 ? "choose" : q < 0.8 ? "turn" : "close" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", k;
      for (k = 80; k <= 100; k++) d += (k === 80 ? "M" : "L") + t.f2(px(k)) + " " + t.f2(py(100 * wrong(k / 100) / PAST));
      out += '<path d="' + d + "L" + X0 + " " + Y0 + 'Z" style="fill:' + WATER + ';fill-opacity:.13;stroke:none"/><path d="' + d + "L" + X1 + " " + Y1 + 'Z" style="fill:' + GONE + ';fill-opacity:.15;stroke:none"/>';
      for (k = 0; k <= 3; k++) out += '<path class="axis" d="M' + X0 + " " + t.f2(py(k / 2)) + "H" + X1 + '" style="stroke-opacity:.25;fill:none"/>' + text(X0 - 7, Math.round(py(k / 2) + 4), (k / 2).toFixed(1), "end");
      for (k = 80; k <= 100; k += 5) out += '<path class="axis" d="M' + t.f2(px(k)) + " " + Y0 + 'v5" style="fill:none"/>' + text(Math.round(px(k)), Y0 + 19, k, "middle");
      out += text(X0 - 32, 22, vi ? "lượng xúc tác theo khối lượng, %" : "loading by mass, %", "start") + text(X1, Y0 + 37, vi ? "độ chọn lọc, %" : "selectivity, %", "end");
      out += '<path d="' + d + '" style="fill:none;stroke:' + ink(ROUND) + ';stroke-width:2"/>';
      out += '<circle cx="' + t.f2(px(v.choice)) + '" cy="' + t.f2(py(v.load)) + '" r="6.5" style="fill:var(--ink, #1a1a1a)"/>';
      var u = 230, rows = [[278, vi ? "xúc tác" : "catalyst", m.catalyst, m.halfload, GONE], [330, vi ? "phần sai" : "mistakes", m.mistakes, m.halfwrong, WATER]];
      for (k = 0; k < 2; k++) {
        var r = rows[k], w = u * r[2] / 1.5;
        out += text(X0 - 32, r[0], r[1], "start", r[4]) + '<rect x="' + (X0 - 32) + '" y="' + (r[0] + 8) + '" width="' + t.f2(w) + '" height="18" style="fill:' + r[4] + ";fill-opacity:.35;stroke:" + ink(r[4]) + '"/>';
        out += '<path d="M' + t.f2(X0 - 32 + w - u * r[3] / 1.5) + " " + (r[0] + 4) + 'v26" style="fill:none;stroke:' + ink(r[4]) + ';stroke-width:1.5;stroke-dasharray:3 2"/>';
        out += text(X1, r[0] + 22, (vi ? "giảm nửa: bớt " : "halved: saves ") + r[3].toFixed(2) + " kg", "end", r[4]);
      }
      return decimals(out, t);
    }
  };
})());
