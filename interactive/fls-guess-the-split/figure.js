/* T1, chapter 7: a guess for the share of vapour, and what the equation of Rachford and Rice says to it; see figure.yaml. */
chbFigure("fls-guess-the-split", (function () {
  var W = 460, H = 280, Z = [0.5, 0.5], K = [8.36 / 4.2, 2.08 / 4.2], LIQ = "#2563EB", VAP = "#A16207", X0 = 48, X1 = 290, Y0 = 232, Y1 = 34, F0 = 340, FOOT = 212, TALL = 140;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, colour, width, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke="' + colour + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="4 4"' : "") + "/>"; }
  function sums(b) { var x = 0, y = 0; Z.forEach(function (z, i) { var a = z / (1 + b * (K[i] - 1)); x += a; y += K[i] * a; }); return [x, y]; }
  function at(b, f) { return [X0 + (X1 - X0) * b, Y0 - (Y0 - Y1) * (f + 0.3) / 0.6]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = sums(v.beta), f = s[1] - s[0];
      return { left: f, liquid: s[0], vapour: s[1], say: Math.abs(f) < 0.004 ? "good" : f > 0 ? "little" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, d = "", q, p = at(v.beta, m.left), zero = at(0, 0)[1];
      function num(x, n) { var s = x.toFixed(n).replace("-", "\u2212"); return vi ? s.replace(".", ",") : s; }
      [-0.2, 0, 0.2].forEach(function (f) { q = at(0, f); out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + q[1].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" style="stroke-opacity:' + (f ? 0.2 : 1) + '"/>' + text(X0 - 6, q[1] + 4, f ? num(f, 1) : "0", "end"); });
      out += line(X0, Y1, X0, Y0, "#6B7280", 1.2);
      [0, 0.5, 1].forEach(function (b) { out += text(at(b, 0)[0], Y0 + 14, vi ? String(b).replace(".", ",") : String(b)); });
      out += text(8, 18, vi ? "vế trái" : "left side", "start") + text((X0 + X1) / 2, Y0 + 36, vi ? "phần hơi, số bạn đoán" : "share of vapour, your guess");
      for (i = 0; i <= 50; i += 1) { q = sums(i / 50); q = at(i / 50, q[1] - q[0]); d += (i ? " L" : "M") + q[0].toFixed(1) + " " + q[1].toFixed(1); }
      out += '<path d="' + d + '" fill="none" stroke="' + LIQ + '" stroke-width="2.2"/>' + line(p[0], p[1], p[0], zero, VAP, 2, true);
      out += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="6" fill="' + VAP + '"/>';
      out += text(X1 - 4, 50, m.say === "good" ? (vi ? "gần đúng rồi" : "you are there") : m.say === "little" ? (vi ? "quá ít hơi: tăng lên" : "too little vapour: go up") : (vi ? "quá nhiều hơi: giảm xuống" : "too much vapour: go down"), "end", VAP);
      /* the two sums of the shares: both must be 1 */
      [[m.liquid, LIQ, vi ? "lỏng" : "liquid"], [m.vapour, VAP, vi ? "hơi" : "vapour"]].forEach(function (b, k) {
        var x = F0 + 58 * k, h = TALL * b[0] / 1.4;
        out += '<rect x="' + x + '" y="' + (FOOT - h).toFixed(1) + '" width="40" height="' + h.toFixed(1) + '" fill="' + b[1] + '" fill-opacity="0.4" stroke="' + b[1] + '" stroke-width="1.2"/>' + text(x + 20, FOOT - h - 6, num(b[0], 2)) + text(x + 20, FOOT + 16, b[2], "middle", b[1]);
      });
      out += line(F0 - 12, FOOT, F0 + 110, FOOT, "#6B7280", 1.2) + line(F0 - 12, FOOT - TALL / 1.4, F0 + 110, FOOT - TALL / 1.4, "#6B7280", 1.2, true) + text(F0 - 16, FOOT - TALL / 1.4 + 4, "1", "end");
      return out + text(F0 + 49, 250, vi ? "tổng các tỉ lệ" : "sum of the shares");
    },
  };
})());
