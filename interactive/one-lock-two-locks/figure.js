/* B3, chapter 10: a repressor that one sugar opens and one that needs both pockets empty; see figure.yaml. The still twin is figs/B3/b3-10-one-lock-two-locks.py. */
chbFigure("one-lock-two-locks", (function () {
  var W = 460, H = 262, L = 46, R = 440, TOP = 40, BOT = 212, INK = ["#B45309", "#0F6868"], GREY = "#64748B", UP = "⁰¹²³⁴";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function free(w, x, k) { return 1 / (1 + w / Math.pow(1 + x, k)); }
  function rise(w, k) { return (Math.pow(9 * w, 1 / k) - 1) / (Math.pow(w / 9, 1 / k) - 1); }
  function X(p) { return L + (p + 1) / 5 * (R - L); }
  function Y(s) { return BOT - s * (BOT - TOP); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = Math.pow(10, v.s / 10), a = free(v.w, x, 1), b = free(v.w, x, 2);
      return { x: x, one: 100 * a, two: 100 * b, rise1: rise(v.w, 1), rise2: rise(v.w, 2), say: b < 0.1 ? "shut" : a < 0.5 ? "ahead" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = v.s / 10;
      (vi ? ["một ổ khoá", "hai ổ khoá"] : ["one lock", "two locks"]).forEach(function (n, k) {
        var a = L + 130 * k;
        out += '<line x1="' + a + '" y1="17" x2="' + (a + 20) + '" y2="17" stroke-width="3" ' + ink("stroke", INK[k]) + "/>" + text(a + 27, 21, n, "start");
      });
      out += axis(L, TOP, L, BOT) + axis(L, BOT, R, BOT);
      [0, 0.1, 0.5, 0.9, 1].forEach(function (q) { out += axis(L - 4, Y(q), L, Y(q)) + text(L - 7, Y(q) + 4, vi ? String(q).replace(".", ",") : q, "end"); });
      [-1, 0, 1, 2, 3, 4].forEach(function (q) { out += axis(X(q), BOT, X(q), BOT + 5) + text(X(q), BOT + 18, q < 0 ? (vi ? "0,1" : "0.1") : q === 0 ? "1" : q === 1 ? "10" : "10" + UP[q]); });
      [1, 2].forEach(function (k) {
        var d = "", lo = Math.log10(Math.pow(v.w / 9, 1 / k) - 1), hi = Math.log10(Math.pow(9 * v.w, 1 / k) - 1);
        for (var j = 0; j <= 200; j++) d += (j ? "L" : "M") + f1(X(-1 + j / 40)) + " " + f1(Y(free(v.w, Math.pow(10, -1 + j / 40), k)));
        out += '<rect x="' + f1(X(lo)) + '" y="' + f1(Y(k === 1 ? 0.1 : 0.05)) + '" width="' + f1(X(hi) - X(lo)) + '" height="4" fill-opacity="0.45" ' + ink("fill", INK[k - 1]) + "/>";
        out += '<path fill="none" stroke-width="2.4" d="' + d + '" ' + ink("stroke", INK[k - 1]) + "/>";
      });
      out += '<line x1="' + f1(X(p)) + '" y1="' + TOP + '" x2="' + f1(X(p)) + '" y2="' + BOT + '" stroke-width="1" stroke-dasharray="3 3" ' + ink("stroke", GREY) + "/>";
      [m.one, m.two].forEach(function (q, k) { out += '<circle cx="' + f1(X(p)) + '" cy="' + f1(Y(q / 100)) + '" r="4.5" ' + ink("fill", INK[k]) + "/>"; });
      return out + text(R, 252, vi ? "đường, gấp hằng số của một túi" : "sugar, times the constant of one pocket", "end");
    },
  };
})());
