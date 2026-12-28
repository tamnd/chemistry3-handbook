/* B3, chapter 10: the shares of the three states of a promoter; see figure.yaml. The still twin is figs/B3/b3-10-move-the-energy.py. */
chbFigure("move-the-energy", (function () {
  var W = 460, H = 262, L = 46, R = 440, TOP = 74, BOT = 212, POL = 0.05, ALL = 4.6e6, INK = ["#64748B", "#B45309", "#0F6868"];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function shares(e, n) { var r = n / ALL * Math.exp(e), z = 1 + POL + r; return [1 / z, POL / z, r / z]; }
  function X(e) { return L + (e - 5) / 15 * (R - L); }
  function Y(s) { return BOT - s * (BOT - TOP); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shares(v.e, v.n), pct = 100 * s[2];
      return { weight: v.n / ALL * Math.exp(v.e), taken: pct, poly: 100 * s[1], fold: 1 / (1 - s[2]), say: pct < 10 ? "open" : pct < 90 ? "half" : "shut" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = shares(v.e, v.n), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = L;
      var names = vi ? ["trống", "polymerase", "protein ức chế"] : ["empty", "polymerase", "repressor"];
      s.forEach(function (q, k) {
        out += '<rect x="' + f1(x) + '" y="30" width="' + f1(q * (R - L)) + '" height="22" fill-opacity="' + (k ? 0.85 : 0.3) + '" ' + ink("fill", INK[k]) + "/>";
        x += q * (R - L);
      });
      out += '<rect x="' + L + '" y="30" width="' + (R - L) + '" height="22" fill="none" stroke-width="1" ' + ink("stroke", INK[0]) + "/>";
      names.forEach(function (n, k) {
        var a = [L, 160, 300][k];
        out += '<rect x="' + a + '" y="11" width="11" height="11" fill-opacity="' + (k ? 0.85 : 0.3) + '" ' + ink("fill", INK[k]) + "/>" + text(a + 17, 21, n, "start");
      });
      out += axis(L, TOP, L, BOT) + axis(L, BOT, R, BOT);
      [0, 0.5, 1].forEach(function (q) { out += axis(L - 4, Y(q), L, Y(q)) + text(L - 7, Y(q) + 4, vi ? String(q).replace(".", ",") : q, "end"); });
      [5, 10, 15, 20].forEach(function (e) { out += axis(X(e), BOT, X(e), BOT + 5) + text(X(e), BOT + 18, e); });
      [0, 1, 2].forEach(function (k) {
        var d = "";
        for (var j = 0; j <= 150; j++) d += (j ? "L" : "M") + f1(X(5 + j / 10)) + " " + f1(Y(shares(5 + j / 10, v.n)[k]));
        out += '<path fill="none" stroke-width="2.4" d="' + d + '" ' + ink("stroke", INK[k]) + "/>";
      });
      out += '<line x1="' + f1(X(v.e)) + '" y1="' + TOP + '" x2="' + f1(X(v.e)) + '" y2="' + BOT + '" stroke-width="1" stroke-dasharray="3 3" ' + ink("stroke", INK[0]) + "/>";
      s.forEach(function (q, k) { out += '<circle cx="' + f1(X(v.e)) + '" cy="' + f1(Y(q)) + '" r="4.5" ' + ink("fill", INK[k]) + "/>"; });
      return out + text(R, 252, vi ? "chỗ đúng tốt hơn bao nhiêu, tính theo RT" : "how much better the right place is, in RT", "end");
    },
  };
})());
