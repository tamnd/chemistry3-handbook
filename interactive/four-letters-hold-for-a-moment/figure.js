/* B3, chapter 11: how often a thread of DNA with free letters at both ends is a ring; see figure.yaml. The still twin is figs/B3/b3-11-four-letters-hold-for-a-moment.py. */
chbFigure("four-letters-hold-for-a-moment", (function () {
  var W = 460, H = 282, L = 62, R = 440, TOP = 30, BOT = 230, RT = 8.314462618e-3 * 310.15, NA = 6.02214076e23, INK = "#1E3A8A", SEAM = "#BE123C", GREY = "#64748B";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function crowd(n) { return 1 / (NA * 4 / 3 * Math.PI * Math.pow(Math.sqrt(2 * 50 * 0.34 * n) * 1e-8, 3)); }
  function share(energy, n) { var x = Math.exp(energy / RT) * crowd(n); return x / (1 + x); }
  function hold(k) { return 5.9 * (k + 1) - 8.1; }
  function X(k) { return L + k / 14 * (R - L); }
  function Y(s) { return TOP - Math.log(s) / Math.LN10 / 10 * (BOT - TOP); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = share(hold(v.k), v.n);
      return { crowd: crowd(v.n) * 1e9, one: 1 / s, say: s < 0.01 ? "rare" : s < 0.9 ? "turns" : "shut" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", j;
      out += axis(L, TOP, L, BOT) + axis(L, BOT, R, BOT);
      [[0, vi ? "luôn luôn" : "always"], [-2, "10⁻²"], [-4, "10⁻⁴"], [-6, "10⁻⁶"], [-8, "10⁻⁸"], [-10, "10⁻¹⁰"]].forEach(function (e) {
        var y = Y(Math.pow(10, e[0]));
        out += axis(L - 4, y, L, y) + text(L - 7, y + 4, e[1], "end");
      });
      for (j = 0; j <= 14; j += 2) out += axis(X(j), BOT, X(j), BOT + 5) + text(X(j), BOT + 18, j);
      for (j = 10; j <= 140; j++) d += (j > 10 ? "L" : "M") + f1(X(j / 10)) + " " + f1(Y(share(hold(j / 10), v.n)));
      out += '<path fill="none" stroke-width="2.4" d="' + d + '" ' + ink("stroke", INK) + "/>";
      var x = X(v.k), y = Y(share(hold(v.k), v.n)), a = Y(share(15.05, v.n));
      out += '<line x1="' + f1(x) + '" y1="' + f1(y) + '" x2="' + f1(x) + '" y2="' + BOT + '" stroke-width="1" stroke-dasharray="3 3" ' + ink("stroke", GREY) + "/>";
      out += '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="6" ' + ink("fill", INK) + "/>";
      out += '<circle class="bg" cx="' + f1(X(4)) + '" cy="' + f1(a) + '" r="5"/><circle cx="' + f1(X(4)) + '" cy="' + f1(a) + '" r="5" fill="none" stroke-width="2" ' + ink("stroke", SEAM) + "/>" + text(X(4) + 11, a + 5, "AATT", "start");
      out += text(L, 17, vi ? "phần thời gian là vòng" : "share of the time as a ring", "start");
      return out + text(R, 270, vi ? "số chữ tự do ở mỗi đầu" : "free letters at each end", "end");
    },
  };
})());
