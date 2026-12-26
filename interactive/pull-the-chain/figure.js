/* P6, chapter 12: twenty links on a line, a pull and a temperature; see figure.yaml. */
chbFigure("pull-the-chain", (function () {
  var W = 440, H = 270, N = 20, WAY = "#1D4ED8", LEFT = "#BE123C", GREY = "#6B7280", K = 0.01380649, A = 13, X0 = 130, Y0 = 34, D = 8;
  // the same numbers as in figs/P6/_p6_12.py: x -> 48271 x mod (2^31 - 1)
  function chances(seed) {
    var s = 7919 * seed, i;
    function next() { s = s * 48271 % 2147483647; return s / 2147483647; }
    for (i = 0; i < 10; i++) next();
    return next;
  }
  var next = chances(4), ORDER = [], i;
  for (i = 0; i < N; i++) ORDER.push([next(), i]);
  ORDER.sort(function (a, b) { return a[0] - b[0]; });
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var y = v.pull / (K * v.temperature), right = N / (1 + Math.exp(-2 * y));
      return { y: y, right: right, end: 2 * right - N, say: v.pull === 0 ? "none" : y < 0.8 ? "soft" : y < 1.8 ? "middle" : "straight" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], n = Math.round(m.right), to = [], x = X0, y = Y0, j, x1, cut = 20 + 400 * m.right / N;
      function line(x1, y1, x2, y2, color, wide, more) {
        out.push('<line x1="' + t.f2(x1) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '" stroke="' + color + '" stroke-width="' + wide + '"' + (more || "") + "/>");
      }
      function text(x, y, s, more) { out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '"' + (more || "") + ">" + s + "</text>"); }
      ORDER.forEach(function (o, k) { to[o[1]] = k < n; });
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      line(X0, 22, X0, Y0 + D * N + 8, GREY, 1, ' stroke-dasharray="4 4"');
      text(X0, 16, vi ? "đầu được giữ" : "the end that is held", ' text-anchor="middle"');
      for (j = 0; j < N; j++) {
        x1 = x + (to[j] ? A : -A);
        line(x, y, x1, y, to[j] ? WAY : LEFT, 4);
        line(x1, y, x1, y + D, GREY, 0.8);
        x = x1;
        y += D;
      }
      out.push('<circle cx="' + X0 + '" cy="' + Y0 + '" r="5" fill="currentColor"/><circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="5" fill="currentColor"/>');
      if (v.pull) {
        x1 = x + 8 + 3.2 * v.pull;
        line(x + 6, y, x1, y, "currentColor", 2.4);
        out.push('<path d="M' + t.f2(x1 + 7) + " " + t.f2(y) + "l-9 -5v10z" + '" fill="currentColor"/>');
      }
      // the links shared out between right and left
      out.push('<rect x="20" y="214" width="' + t.f2(cut - 20) + '" height="18" fill="' + WAY + '" fill-opacity="0.4" stroke="' + WAY + '"/>');
      out.push('<rect x="' + t.f2(cut) + '" y="214" width="' + t.f2(420 - cut) + '" height="18" fill="' + LEFT + '" fill-opacity="0.2" stroke="' + LEFT + '"/>');
      text(20, 252, (vi ? "sang phải: " : "to the right: ") + n, ' style="fill:' + WAY + '"');
      text(420, 252, (vi ? "sang trái: " : "to the left: ") + (N - n), ' text-anchor="end" style="fill:' + LEFT + '"');
      return out.join("");
    }
  };
})());
