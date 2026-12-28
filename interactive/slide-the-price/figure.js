/* B3, chapter 2: the price of the wrong pair decides how many of 200 places are filled with a wrong letter; see figure.yaml. The still twin is figs/B3/b3-02-price-and-share.py. */
chbFigure("slide-the-price", (function () {
  var W = 460, H = 262, RT = 8.314462618 * 310.15 / 1000, N = 200, GOOD = "#1E3A8A", BAD = "#BE123C", BAND = "#0F766E", GREY = "#94A3B8", U = [], z = 20261;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function line(x1, y1, x2, y2, hex, w, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + "/>";
  }
  function box(x, y, w, h, hex, o) {
    return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(h, 0)) + '" fill="' + hex + '" fill-opacity="' + o + '" stroke-width="1.3" ' + ink("stroke", hex) + "/>";
  }
  for (var i = 0; i < N; i++) { z = (z * 16807) % 2147483647; U.push(z / 2147483647); }
  function X(g) { return 30 + g / 60 * 400; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = 1 / (1 + Math.exp(v.g / RT));
      return { one: 1 / f, mean: N * f, wrong: U.filter(function (u) { return u < f; }).length, say: v.g < 1.5 ? "free" : v.g < 8 ? "cheap" : v.g <= 24 ? "band" : v.g < 57 ? "beyond" : "cell" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = 1 / m.one, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += text(30, 20, vi ? "200 chỗ, mỗi chỗ một chữ" : "200 places, one letter in each", "start");
      U.forEach(function (u, i) {
        var x = 30 + 16 * (i % 25), y = 32 + 16 * Math.floor(i / 25), bad = u < f;
        out += '<rect x="' + (x + 1) + '" y="' + (y + 1) + '" width="14" height="14" rx="2" fill="' + (bad ? BAD : GOOD) + '" fill-opacity="' + (bad ? 1 : 0.22) + '"/>';
        if (bad) out += '<path d="M' + (x + 5) + " " + (y + 5) + "l6 6m0 -6l-6 6" + '" stroke="#FFFFFF" stroke-width="1.8" fill="none"/>';
      });
      out += '<rect x="' + f1(X(8)) + '" y="196" width="' + f1(X(24) - X(8)) + '" height="20" fill="' + BAND + '" fill-opacity="0.25"/>' + line(30, 216, 430, 216, GREY, 1.2);
      for (var k = 0; k <= 60; k += 10) out += line(X(k), 216, X(k), 221, GREY, 1.2) + text(X(k), 235, k);
      out += text(X(16), 190, vi ? "cặp sai trong chuỗi xoắn" : "a wrong pair in a helix") + text(X(60), 190, vi ? "tế bào cần" : "a cell needs", "end") + line(X(57.4), 196, X(57.4), 216, BAD, 3);
      out += '<path d="M' + f1(X(v.g)) + ' 216l-6 -12h12Z" ' + ink("fill", GOOD) + "/>";
      return out + text(430, 254, vi ? "giá của cặp sai, kJ/mol" : "price of the wrong pair, kJ/mol", "end");
    },
  };
})());
