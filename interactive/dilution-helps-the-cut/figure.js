/* B2, chapter 5: one molecule becomes two, and dilution helps the side with more particles; see figure.yaml. */
chbFigure("dilution-helps-the-cut", (function () {
  var W = 460, H = 236, K = Math.exp(-23.9 / (8.314462618 * 310.15 / 1000)), DARK = "#1F2937", GREEN = "#15803D", GREY = "#6B7280", L = 250, T = 30, B = 186;
  function share(c) { return 100 * (-K + Math.sqrt(K * K + 4 * K * c)) / (2 * c); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function line(x1, y1, x2, y2, hex, w, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + "/>";
  }
  function X(n) { return L + (n + 7) * 27; }
  function Y(s) { return B - s * (B - T) / 100; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.pow(10, v.n), s = share(c);
      return { c: 1000 * c, s: s, say: s < 10 ? "thick" : s > 90 ? "thin" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x, y, path = "", n;
      for (k = 0; k < 50; k++) {
        x = 14 + 38 * (k % 5); y = 34 + 16.5 * Math.floor(k / 5);
        if (k * 7 % 50 < Math.round(m.s / 2)) out += line(x, y, x + 11, y, GREEN, 5) + line(x + 18, y + 3, x + 29, y + 3, GREEN, 5);
        else out += line(x, y, x + 26, y, DARK, 5);
      }
      out += line(14, 13, 40, 13, DARK, 5) + text(46, 17, vi ? "còn nguyên" : "whole", "start") + line(116, 13, 127, 13, GREEN, 5) + line(132, 13, 143, 13, GREEN, 5) + text(149, 17, vi ? "đã cắt" : "cut", "start");
      out += axis(L, T, L, B) + axis(L, B, X(0), B);
      for (k = 0; k <= 100; k += 25) out += axis(L - 4, Y(k), L, Y(k)) + text(L - 7, Y(k) + 4, k, "end");
      [[-6, "1 \u00B5mol/L"], [-3, "1 mmol/L"], [0, "1 mol/L"]].forEach(function (p) { out += axis(X(p[0]), B, X(p[0]), B + 4) + text(p[0] ? X(p[0]) : W - 4, B + 18, p[1], p[0] ? "middle" : "end"); });
      for (k = 0; k <= 70; k++) { n = -7 + k / 10; path += (k ? "L" : "M") + f1(X(n)) + " " + f1(Y(share(Math.pow(10, n)))); }
      out += '<path d="' + path + '" fill="none" stroke-width="2.2" ' + ink("stroke", GREEN) + "/>" + line(X(v.n), B, X(v.n), Y(m.s), GREY, 1, "4 3");
      out += '<circle cx="' + f1(X(v.n)) + '" cy="' + f1(Y(m.s)) + '" r="5.5" ' + ink("fill", GREEN) + "/>";
      out += text(L - 24, 17, vi ? "phần đã cắt, %" : "share that is cut, %", "start");
      return out + text((L + X(0)) / 2, 226, vi ? "lượng ban đầu" : "amount at the start") + text(109, 226, vi ? "50 phân tử" : "50 molecules");
    },
  };
})());
