/* B2, chapter 2: the share of the product and the standard value decide the slope; see figure.yaml. */
chbFigure("slope-of-a-mixture", (function () {
  var W = 460, H = 262, RT = 8.314462618 * 310.15 / 1000, START = "#A16207", PRODUCT = "#0E7490", Q = "#B45309", REST = "#0F6868", GREY = "#6B7280", MID = 98;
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
  function A(q) { return 70 + (Math.log(q) / Math.LN10 + 3) / 6 * 370; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = v.s / (100 - v.s), d = v.g + RT * Math.log(q);
      return { q: q, k: Math.exp(-v.g / RT), d: d, say: Math.abs(d) < 0.15 ? "rest" : d < 0 ? "forward" : "back" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, n, full, y = MID - 3 * m.d, base = 212;
      var hex = m.say === "rest" ? GREY : m.d < 0 ? REST : "#BE123C";
      for (k = 0; k < 200; k++) {
        n = k * 73 % 200;
        full = n < Math.round(2 * v.s);
        out += '<circle cx="' + f1(20 + 9 * (k % 20)) + '" cy="' + f1(54 + 9 * Math.floor(k / 20)) + '" r="3.2" stroke-width="1" fill="' + (full ? PRODUCT : "none") + '" ' + ink("stroke", full ? PRODUCT : START) + "/>";
      }
      out += '<circle cx="20" cy="22" r="3.2" fill="none" stroke-width="1" ' + ink("stroke", START) + "/>" + text(28, 26, vi ? "chất đầu" : "start", "start");
      out += '<circle cx="112" cy="22" r="3.2" fill="' + PRODUCT + '" stroke-width="1" ' + ink("stroke", PRODUCT) + "/>" + text(120, 26, vi ? "sản phẩm" : "product", "start");
      out += line(230, MID, 385, MID, GREY, 1, "4 4") + line(230, MID, 280, MID, START, 5) + line(335, y, 385, y, PRODUCT, 5);
      out += line(282, MID, 333, y, hex, 2.2) + text(391, y + 4, (Math.abs(m.d) < 0.05 ? "" : m.d < 0 ? "\u2212" : "+") + Math.abs(m.d).toFixed(1), "start");
      out += text(230, 14, vi ? "\u0394G, kJ/mol" : "\u0394G, kJ/mol", "start");
      out += axis(A(0.001), base, A(1000), base);
      for (k = -3; k <= 3; k++) out += axis(A(Math.pow(10, k)), base - 4, A(Math.pow(10, k)), base + 4) + text(A(Math.pow(10, k)), base + 18, ["0.001", "0.01", "0.1", "1", "10", "100", "1000"][k + 3]);
      out += line(A(m.k), base - 13, A(m.k), base + 5, REST, 5);
      out += '<circle cx="' + f1(A(m.q)) + '" cy="' + base + '" r="5" ' + ink("fill", Q) + "/>";
      out += '<circle cx="18" cy="202" r="5" ' + ink("fill", Q) + "/>" + text(30, 206, "Q", "start") + line(18, 215, 18, 230, REST, 5) + text(30, 227, "K\u2032", "start");
      return decimals(out + text(A(1), 252, vi ? "sản phẩm chia cho chất đầu" : "product divided by start"), t);
    },
  };
})());
